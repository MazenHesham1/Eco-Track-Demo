import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import PasswordResetCode
from django.contrib.auth.decorators import login_required
from .forms import UserEditForm, ProfileEditForm
from .models import Profile
from django.http import JsonResponse
from .models import Notification
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth import update_session_auth_hash
from .models import TwoFactorCode
import base64
from django.core.files.base import ContentFile




User = get_user_model()



def login_view(request):
    next_url = request.GET.get("next") or request.POST.get("next") or ""

    if request.method == "POST":
        email = (request.POST.get("email") or "").strip().lower()
        password = request.POST.get("password") or ""

        user_obj = User.objects.filter(email__iexact=email).first()
        if not user_obj:
            messages.error(request, "Email or password is incorrect.")
            return render(request, "accounts/login.html", {"next": next_url})

        user = authenticate(request, username=user_obj.username, password=password)
        if user is None:
            messages.error(request, "Email or password is incorrect.")
            return render(request, "accounts/login.html", {"next": next_url})

        if not request.POST.get("remember"):
            request.session.set_expiry(0)

        profile, _ = Profile.objects.get_or_create(user=user)

        if profile.two_factor_enabled:
            TwoFactorCode.objects.filter(user=user).delete()
            code = TwoFactorCode.generate_code()
            TwoFactorCode.objects.create(user=user, code=str(code))

            send_mail(
                "Your ECO Track login code",
                f"Your login verification code is: {code}",
                None,
                [user.email],
                fail_silently=False,
            )

            request.session["pending_2fa_user_id"] = user.id
            request.session["pending_2fa_next"] = next_url
            return redirect("verify_2fa")

        login(request, user)

        if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
            return redirect(next_url)

        return redirect("/accounts/profile/edit/")

    return render(request, "accounts/login.html", {"next": next_url})

def register_view(request):
    if request.method == "POST":
        full_name = (request.POST.get("fullname") or "").strip()
        email = (request.POST.get("email") or "").strip().lower()
        password = request.POST.get("password") or ""
        confirm_password = request.POST.get("confirm_password") or ""

        if not full_name or not email or not password:
            messages.error(request, "Please fill all required fields.")
            return render(request, "accounts/register.html")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "accounts/register.html")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "This email is already registered.")
            return render(request, "accounts/register.html")

        base_username = email.split("@")[0]
        username = base_username
        i = 1
        while User.objects.filter(username=username).exists():
            i += 1
            username = f"{base_username}{i}"

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=full_name,  
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "accounts/register.html")


def logout_view(request):
    logout(request)
    return redirect("login")



def forget_view(request):
    if request.method == "POST":
        email = (request.POST.get("email") or "").strip().lower()

        user = User.objects.filter(email__iexact=email).first()
        if not user:
            messages.error(request, "Email not found")
            return render(request, "accounts/forget.html")

        code = str(random.randint(100000, 999999))

        PasswordResetCode.objects.create(
            user=user,
            code=code,
            expires_at=timezone.now() + timedelta(minutes=10),
        )

        send_mail(
            "ECO Track Password Reset Code",
            f"Your reset code is: {code}",
            None,
            [user.email],
            fail_silently=False,
        )

        request.session["reset_email"] = user.email  
        return redirect("verify_code")

    return render(request, "accounts/forget.html")

def verify_code_view(request):
    email = request.session.get("reset_email")
    if not email:
        messages.error(request, "Start from Forgot Password.")
        return redirect("forget")

    user = User.objects.filter(email__iexact=email).first()
    if not user:
        messages.error(request, "Invalid user.")
        return redirect("forget")

    if request.method == "POST":
        entered_code = (
            (request.POST.get("d1") or "") +
            (request.POST.get("d2") or "") +
            (request.POST.get("d3") or "") +
            (request.POST.get("d4") or "") +
            (request.POST.get("d5") or "") +
            (request.POST.get("d6") or "")
        ).strip()

        print("ENTERED:", repr(entered_code))

        reset_obj = PasswordResetCode.objects.filter(
            user=user,
            code=entered_code,
            used=False
        ).order_by("-created_at").first()

        if not reset_obj:
            messages.error(request, "Wrong code.")
            return render(request, "accounts/verify_code.html")

        if reset_obj.is_expired():
            messages.error(request, "Code expired. Please request a new one.")
            return render(request, "accounts/verify_code.html")

        reset_obj.used = True
        reset_obj.save()
        request.session["reset_verified"] = True
        request.session["reset_code_id"] = reset_obj.id
        return redirect("reset_password")

    return render(request, "accounts/verify_code.html")



def reset_password_view(request):
    email = request.session.get("reset_email")
    if not email:
        messages.error(request, "Please start from Forgot Password.")
        return redirect("forget")

    user = User.objects.filter(email__iexact=email).first()
    if not user:
        messages.error(request, "Invalid user.")
        return redirect("forget")

    if request.method == "POST":
        password = request.POST.get("new_password") or ""
        confirm = request.POST.get("confirm_password") or ""

        if not password:
            messages.error(request, "Password cannot be empty.")
            return render(request, "accounts/reset_password.html")

        if len(password) < 8:
            messages.error(request, "Password must be at least 8 characters.")
            return render(request, "accounts/reset_password.html")

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return render(request, "accounts/reset_password.html")

        user.set_password(password)
        user.save()

        profile, _ = Profile.objects.get_or_create(user=user)
        profile.password_changed_at = timezone.now()
        profile.save()

        for k in ["reset_email", "reset_verified", "reset_code_id"]:
            request.session.pop(k, None)

        messages.success(request, "Password changed successfully.")
        return redirect("login")

    return render(request, "accounts/reset_password.html")

def resend_code_view(request):
    email = request.session.get("reset_email")
    if not email:
        return redirect("forget")

    user = User.objects.filter(email__iexact=email).first()
    if not user:
        return redirect("forget")

    PasswordResetCode.objects.filter(user=user, used=False).update(used=True)

    code = str(random.randint(100000, 999999))
    PasswordResetCode.objects.create(
        user=user,
        code=code,
        expires_at=timezone.now() + timedelta(minutes=10),
    )

    send_mail(
        "ECO Track Password Reset Code",
        f"Your reset code is: {code}",
        None,
        [user.email],
        fail_silently=False,
    )

    messages.success(request, "A new code has been sent to your email.")
    return redirect("verify_code")


@login_required
def edit_profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    user = request.user

    if request.method == "POST":

        if request.POST.get("remove_avatar") == "1":
            if profile.avatar:
                profile.avatar.delete(save=False)
            profile.avatar = None
            profile.save()
            Notification.objects.create(
                user=user,
                title="Avatar removed",
                message="Your profile photo was removed.",
                is_read=False
            )
            return redirect("edit_profile")

        full_name = (request.POST.get("full_name") or "").strip()
        email = (request.POST.get("email") or "").strip()

        if full_name:
            parts = full_name.split(" ", 1)
            user.first_name = parts[0]
            user.last_name = parts[1] if len(parts) > 1 else ""

        if email:
            user.email = email

        user.save()

        cropped_avatar = request.POST.get("cropped_avatar")
        if cropped_avatar:
            format, imgstr = cropped_avatar.split(";base64,")
            ext = format.split("/")[-1]
            file_name = f"avatar_{user.id}_{int(timezone.now().timestamp())}.{ext}"
            profile.avatar.save(file_name, ContentFile(base64.b64decode(imgstr)), save=True)
        elif request.FILES.get("avatar"):
            profile.avatar = request.FILES["avatar"]
            profile.save()

        Notification.objects.create(
            user=user,
            title="Profile updated",
            message="Your profile information was updated successfully.",
            is_read=False
        )

        return redirect("edit_profile")

    return render(request, "accounts/edit_profile.html", {"profile": profile})

@login_required
def notifications_api(request):
    notifications = Notification.objects.filter(user=request.user)[:10]

    data = []
    for n in notifications:
        data.append({
            "id": n.id,
            "title": n.title,
            "message": n.message,
            "is_read": n.is_read,
            "created_at": n.created_at.strftime("%Y-%m-%d %H:%M"),
        })

    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()

    return JsonResponse({
        "notifications": data,
        "unread_count": unread_count
    })

@login_required
@require_POST
def notification_mark_read(request, pk):
    Notification.objects.filter(user=request.user, pk=pk).update(is_read=True)
    return JsonResponse({"success": True})


@login_required
def change_password_view(request):
    if request.method == "POST":
        old_password = request.POST.get("old_password") or ""
        new_password = request.POST.get("new_password") or ""
        confirm_password = request.POST.get("confirm_password") or ""

        if not old_password or not new_password or not confirm_password:
            messages.error(request, "Please fill in all fields.")
            return render(request, "accounts/change_password.html")

        if not request.user.check_password(old_password):
            messages.error(request, "Old password is incorrect.")
            return render(request, "accounts/change_password.html")

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return render(request, "accounts/change_password.html")

        if len(new_password) < 8:
            messages.error(request, "New password must be at least 8 characters.")
            return render(request, "accounts/change_password.html")

        request.user.set_password(new_password)
        request.user.save()
        profile, _ = Profile.objects.get_or_create(user=request.user)
        profile.password_changed_at = timezone.now()
        profile.save()

        update_session_auth_hash(request, request.user)

        Notification.objects.create(
            user=request.user,
            title="Password changed",
            message="Your account password was changed successfully.",
            is_read=False
        )

        messages.success(request, "Password changed successfully.")
        return redirect("edit_profile")

    return render(request, "accounts/change_password.html")


@login_required
def enable_2fa_view(request):
    TwoFactorCode.objects.filter(user=request.user).delete()

    code = str(TwoFactorCode.generate_code())
    print("SENT 2FA CODE:", repr(code))

    TwoFactorCode.objects.create(
        user=request.user,
        code=code,
        is_used=False
    )

    send_mail(
        "Your ECO Track verification code",
        f"Your verification code is: {code}",
        None,
        [request.user.email],
        fail_silently=False,
    )

    request.session["pending_2fa_user_id"] = request.user.id
    request.session["enable_2fa_mode"] = True

    return redirect("verify_2fa")

import uuid
def verify_2fa_view(request):
    user_id = request.session.get("pending_2fa_user_id")
    if not user_id:
        return redirect("login")

    user = User.objects.filter(id=user_id).first()
    if not user:
        return redirect("login")

    context = {"masked_email": mask_email(user.email)}

    if request.method == "POST":
        code = (request.POST.get("code") or "").strip()

        all_codes = TwoFactorCode.objects.filter(user=user).order_by("-created_at")
        tf_code = all_codes.filter(code=str(code), is_used=False).first()

        if not tf_code:
            # Check backup code
            profile, _ = Profile.objects.get_or_create(user=user)
            if code == profile.backup_code and code.upper() == profile.backup_code.upper():
                profile.backup_code = None
                profile.save()

                if request.session.get("enable_2fa_mode"):
                    profile.two_factor_enabled = True
                    profile.two_factor_verified = True
                    profile.save()
                    request.session.pop("enable_2fa_mode", None)
                    request.session.pop("pending_2fa_user_id", None)
                    messages.success(request, "Two-factor authentication enabled.")
                    return redirect("edit_profile")

                login(request, user, backend="django.contrib.auth.backends.ModelBackend")
                request.session.pop("pending_2fa_user_id", None)
                return redirect("edit_profile")

            messages.error(request, "Invalid code.")
            return render(request, "accounts/verify_2fa.html", context)

        if tf_code.is_expired():
            messages.error(request, "Code expired.")
            return render(request, "accounts/verify_2fa.html", context)

        tf_code.is_used = True
        tf_code.save()

        if request.session.get("enable_2fa_mode"):
            profile, _ = Profile.objects.get_or_create(user=user)
            profile.two_factor_enabled = True
            profile.two_factor_verified = True
            profile.backup_code = str(uuid.uuid4())[:8]
            profile.save()
            send_mail(
                "Your Eco Track backup code recovery",
                f"Your backup code is: {profile.backup_code}",
                None,
                [user.email],
                fail_silently=False,
            )
            request.session.pop("enable_2fa_mode", None)
            request.session.pop("pending_2fa_user_id", None)
            return redirect("edit_profile")

        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        request.session.pop("pending_2fa_user_id", None)
        return redirect("edit_profile")

    return render(request, "accounts/verify_2fa.html", context)

def mask_email(email):
    local, domain = email.split("@")
    masked_local = local[0] + "*" * (len(local) - 1)
    return f"{masked_local}@{domain}"




def resend_2fa_code_view(request):
    user_id = request.session.get("pending_2fa_user_id")
    if not user_id:
        messages.error(request, "Session expired. Please login again.")
        return redirect("login")

    user = User.objects.filter(id=user_id).first()
    if not user:
        messages.error(request, "User not found.")
        return redirect("login")

    TwoFactorCode.objects.filter(user=user).delete()

    code = str(TwoFactorCode.generate_code())

    TwoFactorCode.objects.create(
        user=user,
        code=code,
        is_used=False
    )

    send_mail(
        "Your ECO Track verification code",
        f"Your verification code is: {code}",
        None,
        [user.email],
        fail_silently=False,
    )

    messages.success(request, "A new verification code has been sent to your email.")
    return redirect("verify_2fa")


@login_required
def post_login_router(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if profile.two_factor_enabled:
        TwoFactorCode.objects.filter(user=request.user).delete()

        code = str(TwoFactorCode.generate_code())
        print("GOOGLE 2FA CODE:", code)

        TwoFactorCode.objects.create(
            user=request.user,
            code=code,
            is_used=False
        )

        send_mail(
            "Your ECO Track login code",
            f"Your login verification code is: {code}",
            None,
            [request.user.email],
            fail_silently=False,
        )

        user_id = request.user.id
        logout(request)

        request.session["pending_2fa_user_id"] = user_id
        request.session["pending_2fa_next"] = ""
        return redirect("verify_2fa")

    return redirect("edit_profile")

@login_required
def disable_2fa_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    profile.two_factor_enabled = False
    profile.two_factor_verified = False
    profile.save()

    Notification.objects.create(
        user=request.user,
        title="Two-Factor Disabled",
        message="Two-factor authentication was disabled.",
        is_read=False
    )

    return redirect("edit_profile")

@login_required
def notifications_list(request):
    qs = Notification.objects.filter(user=request.user).order_by("-created_at")[:30]
    data = [
        {
            "id": n.id,
            "title": n.title,
            "message": n.message,
            "is_read": n.is_read,
            "created_at": n.created_at.isoformat(),
        }
        for n in qs
    ]
    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
    return JsonResponse({"unread_count": unread_count, "notifications": data})

@login_required
@require_POST
def notification_mark_read(request, pk):
    Notification.objects.filter(user=request.user, pk=pk).update(is_read=True)
    return JsonResponse({"success": True})


def notifications_mark_all_read(request):
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return JsonResponse({"success": True})