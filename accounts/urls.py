from django.urls import path
from core import views
from accounts import views as acc_views

urlpatterns = [
    path('login/', acc_views.login_view, name='login'),
    path('register/', acc_views.register_view, name='register'),
    path('logout/', acc_views.logout_view, name='logout'),
    path('forget/', acc_views.forget_view, name='forget'),
    path('verify-code/', acc_views.verify_code_view, name='verify_code'),
    path('reset-password/', acc_views.reset_password_view, name='reset_password'),
    path('resend-code/', acc_views.resend_code_view, name='resend_code'),
    path("profile/edit/", acc_views.edit_profile_view, name="edit_profile"),
    path("change-password/", acc_views.change_password_view, name="change_password"),
    path("verify-2fa/", acc_views.verify_2fa_view, name="verify_2fa"),
    path("enable-2fa/", acc_views.enable_2fa_view, name="enable_2fa"),
    path("disable-2fa/", acc_views.disable_2fa_view, name="disable_2fa"),
    path("post-login/", acc_views.post_login_router, name="post_login"),
    path("resend-2fa-code/", acc_views.resend_2fa_code_view, name="resend_2fa_code"),
    path("api/notifications/", acc_views.notifications_list, name="notifications_list"),
    path("api/notifications/mark-read/<int:pk>/", acc_views.notification_mark_read, name="notification_mark_read"),
    path("api/notifications/mark-all-read/", acc_views.notifications_mark_all_read, name="notifications_mark_all_read"),
    path("notifications/mark-all-read/", acc_views.notifications_mark_all_read, name="notifications_mark_all_read"),
]

