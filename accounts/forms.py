from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserEditForm(forms.ModelForm):
    full_name = forms.CharField(max_length=150, required=True)

    class Meta:
        model = User
        fields = ["email"]

    def init(self, *args, **kwargs):
        super().init(*args, **kwargs)
        if self.instance:
            self.fields["full_name"].initial = self.instance.first_name

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["avatar"]