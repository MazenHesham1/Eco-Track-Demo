from django.contrib import admin
from .models import PasswordResetCode , Profile , TwoFactorCode

admin.site.register(PasswordResetCode)
admin.site.register(Profile)
admin.site.register(TwoFactorCode)