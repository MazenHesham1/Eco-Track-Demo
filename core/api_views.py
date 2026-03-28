from rest_framework import generics
from django.urls import reverse
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from accounts.views import User
from .models import ContactMessage
from .serializers import ContactMessageSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Location
from .serializers import LocationSerializer


class ContactCreateAPIView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def perform_create(self, serializer):
        msg = serializer.save()

        request = self.request
        home_url = request.build_absolute_uri("/")
        contact_url = request.build_absolute_uri(reverse("contact"))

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

class ContactDetailAPIView(generics.RetrieveDestroyAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    lookup_field = 'pk'


class ReportsAPIView(APIView):
    def get(self, request):
        total_users = User.objects.count()
        data = {
            "total_users": total_users,
            "total_requests": ContactMessage.objects.count(),
            "waste_diversion": 75,
        }
        return Response(data)



@api_view(["GET"])
def reports_charts_api(request):
    payload = {
        "waste_by_month": [
            {"month": "Jan", "value": 120},
            {"month": "Feb", "value": 90},
            {"month": "Mar", "value": 150},
        ],
        "waste_by_type": [
            {"name": "Plastic", "value": 40},
            {"name": "Paper", "value": 25},
            {"name": "Metal", "value": 35},
        ],
        "requests_by_status": [
            {"name": "Open", "value": 10},
            {"name": "In Progress", "value": 7},
            {"name": "Done", "value": 28},
        ],
    }
    return Response(payload)



@api_view(["GET"])
def recent_activities_api(request):
    activities = [
        {"id": 1, "text": "New report submitted", "time": "2 minutes ago"},
        {"id": 2, "text": "Waste pickup completed", "time": "1 hour ago"},
        {"id": 3, "text": "User updated profile", "time": "Today"},
    ]
    return Response({"results": activities})




@api_view(["GET"])
def locations_api(request):
    queryset = Location.objects.filter(is_active=True)

    search = request.GET.get("search")
    location_type = request.GET.get("type")
    open_only = request.GET.get("open")

    if search:
        queryset = queryset.filter(name__icontains=search) | queryset.filter(address__icontains=search)

    if location_type:
        queryset = queryset.filter(location_type=location_type)

    if open_only == "true":
        queryset = queryset.filter(is_open=True)

    serializer = LocationSerializer(queryset, many=True)
    return Response(serializer.data)