import re
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import EmailMultiAlternatives
from django.core.paginator import Paginator
from django.db.models import Sum, Count, Q
from django.db.models.functions import TruncDay, TruncMonth
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.html import strip_tags

from accounts.models import Notification
from core.models import Request, WasteRecord
from .forms import ComplaintForm, ContactMessageForm
from .models import (
    CollectionPoint, Complaint, ComplaintImage,
    ContactMessage, Service,
)

def contact_view(request):
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            msg = form.save()

            home_url = request.build_absolute_uri('/')  
            contact_url = request.build_absolute_uri(reverse('contact'))

            context = {
                "msg": msg,
                "home_url": home_url,
                "contact_url": contact_url,
                "site_name": "ECO Track",
            }

            html_body = render_to_string("emails/contact_confirm.html", context)
            text_body = render_to_string("emails/contact_confirm.txt", context)

            email = EmailMultiAlternatives(
                subject=f"✅ Message Sent Successfully - {msg.subject}",
                body=text_body,
                from_email=None,
                to=[msg.email],
            )
            email.attach_alternative(html_body, "text/html")
            email.send(fail_silently=True)

            return redirect(reverse('contact_success', kwargs={'pk': msg.pk}))
    else:
        form = ContactMessageForm()

    return render(request, 'contact-page.html', {'form': form})


def contact_success_view(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    return render(request, "success.html", {"msg": msg})


def home_view(request):
    User = get_user_model()

    # Active users
    active_users = User.objects.count()

    # Collection points
    collection_points = CollectionPoint.objects.count()

    # Total waste
    total_kg = WasteRecord.objects.aggregate(total=Sum("quantity_kg"))["total"] or 0

    # Recycled waste
    recycled_kg = WasteRecord.objects.filter(is_recycled=True).aggregate(
        total=Sum("quantity_kg")
    )["total"] or 0

    # Tons recycled (kg → tons)
    tons_recycled = int(total_kg / 1000)

    # Waste diversion rate
    if total_kg > 0:
        waste_rate = int((recycled_kg / total_kg) * 100)
    else:
        waste_rate = 0

    stats = {
        "tons_recycled": tons_recycled,
        "collection_points": collection_points,
        "active_users": active_users,
        "waste_diversion_rate": waste_rate,
    }

    return render(request, "home.html", {"stats": stats})

def services_view(request):
    return render(request, "services.html")

def about_view(request):
    return render(request, "about.html")

def reports_view(request):
    return render(request, "reports.html")

def map_view(request):
    return render(request, "map.html")


def services_list_view(request):
    services = Service.objects.all()
    return render(request, "services.html", {"services": services})

def service_detail_view(request, slug):
    service = get_object_or_404(Service, slug=slug)
    return render(request, "service_detail.html", {"service": service})

def service_waste_view(request):
    return render(request, "service_waste.html")

def service_recycling_view(request):
    return render(request, "recycling_service.html")

def reports_page(request):
    return render(request, "reports/reports.html")





def reports_api(request):
    range_param = request.GET.get("range", "3m")
    now = timezone.now()

    if range_param == "7d":
        start_date = now - timedelta(days=7)
        group_by = TruncDay("created_at")
        label_format = "%d %b"
    elif range_param == "3m":
        start_date = now - timedelta(days=90)
        group_by = TruncMonth("created_at")
        label_format = "%b"
    elif range_param == "6m":
        start_date = now - timedelta(days=180)
        group_by = TruncMonth("created_at")
        label_format = "%b"
    elif range_param == "1y":
        start_date = now - timedelta(days=365)
        group_by = TruncMonth("created_at")
        label_format = "%b"
    else:
        start_date = now - timedelta(days=90)
        group_by = TruncMonth("created_at")
        label_format = "%b"

    waste_by_month_qs = (
        WasteRecord.objects
        .filter(created_at__gte=start_date)
        .annotate(period=group_by)
        .values("period")
        .annotate(value=Sum("quantity_kg"))
        .order_by("period")
    )

    waste_by_month = [
        {
            "month": item["period"].strftime(label_format),
            "value": item["value"] or 0,
        }
        for item in waste_by_month_qs
    ]

    waste_by_type_qs = (
        WasteRecord.objects
        .filter(created_at__gte=start_date)
        .values("waste_type")
        .annotate(value=Sum("quantity_kg"))
        .order_by("waste_type")
    )

    waste_by_type = [
        {
            "name": item["waste_type"].capitalize(),
            "value": item["value"] or 0,
        }
        for item in waste_by_type_qs
    ]

    recycled_qs = (
        WasteRecord.objects
        .filter(created_at__gte=start_date, is_recycled=True)
        .annotate(period=group_by)
        .values("period")
        .annotate(recycled=Sum("quantity_kg"))
        .order_by("period")
    )

    total_qs = (
        WasteRecord.objects
        .filter(created_at__gte=start_date)
        .annotate(period=group_by)
        .values("period")
        .annotate(total=Sum("quantity_kg"))
        .order_by("period")
    )

    recycled_map = {item["period"]: item["recycled"] or 0 for item in recycled_qs}
    total_map = {item["period"]: item["total"] or 0 for item in total_qs}

    recycling_trend = []
    for period in total_map:
        total = total_map[period]
        recycled = recycled_map.get(period, 0)
        rate = round((recycled / total) * 100, 2) if total > 0 else 0

        recycling_trend.append({
            "month": period.strftime(label_format),
            "rate": rate,
        })

    requests_by_status_qs = (
        Request.objects
        .values("status")
        .annotate(value=Count("id"))
        .order_by("status")
    )

    requests_by_status = [
        {"name": item["status"], "value": item["value"]}
        for item in requests_by_status_qs
    ]

    return JsonResponse({
        "waste_by_month": waste_by_month,
        "waste_by_type": waste_by_type,
        "recycling_trend": recycling_trend,
        "requests_by_status": requests_by_status,
    })




@login_required(login_url='login')
def report_issue(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST, request.FILES)

        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.name = request.user.get_full_name() or request.user.username
            complaint.email = request.user.email
            complaint.save()
            Notification.objects.create(
                user=request.user,
                title="Complaint Submitted",
                message=f"Your complaint '{complaint.title}' has been submitted successfully."
            )

            for img in request.FILES.getlist("images"):
                ComplaintImage.objects.create(
                    complaint=complaint,
                    image=img
                )

            subject = "Complaint Submitted Successfully - ECO Track"

            html_content = render_to_string("emails/complaint_confirm.html", {
                "user": request.user,
                "complaint": complaint,
                "request": request,
            })

            text_content = strip_tags(html_content)

            email = EmailMultiAlternatives(
                subject=subject,
                body=text_content,
                to=[request.user.email],
            )

            email.attach_alternative(html_content, "text/html")
            email.send()

            return render(request, "complaints/success.html", {
                "complaint": complaint
            })

        return HttpResponse(form.errors.as_json())

    form = ComplaintForm()
    return render(request, "complaints/report_issue.html", {"form": form})




@login_required(login_url='login')
def my_complaints(request):
    complaints = Complaint.objects.filter(user=request.user).order_by("-created_at")

    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "").strip()
    date = request.GET.get("date", "").strip()


    
    if search:
        complaints = complaints.filter(
            Q(title__icontains=search) |
            Q(category__icontains=search) |
            Q(category__iexact=search.replace(" ", "_").lower())
        )

    if status:
        complaints = complaints.filter(status=status)

    if date:
        today = timezone.now().date()

        if date == "7_days":
            complaints = complaints.filter(created_at__date__gte=today - timedelta(days=7))
        elif date == "30_days":
            complaints = complaints.filter(created_at__date__gte=today - timedelta(days=30))
        elif date == "90_days":
            complaints = complaints.filter(created_at__date__gte=today - timedelta(days=90))
        elif date == "this_year":
            complaints = complaints.filter(created_at__year=today.year)

    paginator = Paginator(complaints, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "complaints": page_obj,
        "page_obj": page_obj,
        "search": search,
        "status_filter": status,
        "date_filter": date,
    }
    return render(request, "complaints/my_complaints.html", context)


@login_required(login_url='login')
def track_complaint_detail(request, complaint_id):
    complaint = get_object_or_404(
        Complaint,
        complaint_id=complaint_id,
        user=request.user
    )

    steps = [
        {
            "title": "Submitted",
            "done": True,
            "active": complaint.status == "NEW",
            "date": complaint.created_at
        },
        {
            "title": "In Progress",
            "done": complaint.status in ["IN_PROGRESS", "RESOLVED"],
            "active": complaint.status == "IN_PROGRESS",
            "date": complaint.updated_at if complaint.status != "NEW" else None
        },
        {
            "title": "Resolved",
            "done": complaint.status == "RESOLVED",
            "active": complaint.status == "RESOLVED",
            "date": complaint.resolved_at if complaint.status == "RESOLVED" else None
        },
    ]

    return render(request, "complaints/track_detail.html", {
        "complaint": complaint,
        "steps": steps,
    })


@login_required(login_url='login')
def edit_complaint(request, complaint_id):
    complaint = get_object_or_404(
        Complaint,
        complaint_id=complaint_id,
        user=request.user
    )

    if request.method == "POST":
        complaint.title = request.POST.get("title", complaint.title)
        complaint.category = request.POST.get("category", complaint.category)
        complaint.description = request.POST.get("description", complaint.description)
        complaint.address = request.POST.get("address", complaint.address)
        complaint.urgency = request.POST.get("urgency", complaint.urgency)
        complaint.latitude = request.POST.get("latitude") or complaint.latitude
        complaint.longitude = request.POST.get("longitude") or complaint.longitude

        if complaint.status == "RESOLVED" and not complaint.resolved_at:
            complaint.resolved_at = timezone.now()
        elif complaint.status != "RESOLVED":
            complaint.resolved_at = None

        complaint.save()  

        delete_ids = request.POST.getlist("delete_images")
        if delete_ids:
            ids = [x for x in delete_ids if str(x).isdigit()]
            ComplaintImage.objects.filter(
                complaint=complaint,
                id__in=ids
            ).delete()

        for img in request.FILES.getlist("new_images"):
            ComplaintImage.objects.create(
                complaint=complaint,
                image=img
            )

        Notification.objects.create(
            user=request.user,
            title="Complaint Updated",
            message=f"Your complaint '{complaint.title}' has been updated successfully."
        )

        return redirect("track_complaint_detail", complaint_id=complaint.complaint_id)

    return render(request, "complaints/edit_complaint.html", {
        "complaint": complaint
    })


@login_required(login_url='login')
def manage_complaints(request):
    if not request.user.is_staff:
        return redirect("home")

    complaints = Complaint.objects.select_related("user").all().order_by("-created_at")

    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "").strip()
    category = request.GET.get("category", "").strip()
    urgency = request.GET.get("urgency", "").strip()

    if search:
        complaints = complaints.filter(
            Q(title__icontains=search) |
            Q(complaint_id__icontains=search) |
            Q(name__icontains=search) |
            Q(user__username__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search)
        )

    if status:
        complaints = complaints.filter(status=status)

    if category:
        complaints = complaints.filter(category=category)

    if urgency:
        complaints = complaints.filter(urgency=urgency)

    paginator = Paginator(complaints, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "complaints": page_obj,
        "page_obj": page_obj,
        "search": search,
        "status_filter": status,
        "category_filter": category,
        "urgency_filter": urgency,

        "total_complaints": Complaint.objects.count(),
        "new_reports": Complaint.objects.filter(status="NEW").count(),
        "in_progress": Complaint.objects.filter(status="IN_PROGRESS").count(),
        "resolved": Complaint.objects.filter(status="RESOLVED").count(),
    }
    return render(request, "admin/manage_complaints.html", context)



from django.contrib import messages

@login_required(login_url='login')
def admin_complaint_review(request, complaint_id):
    if not request.user.is_staff:
        return redirect("home")

    complaint = get_object_or_404(Complaint, complaint_id=complaint_id)

    if request.method == "POST":
        new_status = request.POST.get("status", complaint.status)
        admin_note = request.POST.get("admin_note", "").strip()

        complaint.status = new_status
        complaint.admin_note = admin_note

        if new_status == "RESOLVED" and not complaint.resolved_at:
            complaint.resolved_at = timezone.now()
        elif new_status != "RESOLVED":
            complaint.resolved_at = None

        complaint.save()

        if complaint.user:
            Notification.objects.create(
                user=complaint.user,
                title="Complaint Status Updated",
                message=f"Your complaint '{complaint.title}' is now {complaint.get_status_display()}."
            )

        messages.success(request, "Complaint updated successfully.")
        return redirect("admin_complaint_review", complaint_id=complaint.complaint_id)

    return render(request, "admin/admin_complaint_review.html", {
        "complaint": complaint
    })