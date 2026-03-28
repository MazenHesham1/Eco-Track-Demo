from django import forms
from .models import ContactMessage , Complaint

class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'phone', 'subject', 'message']


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = [
            "title",
            "description",
            "category",
            "urgency",
            "name",
            "email",
            "phone",
            "address",
            "latitude",
            "longitude",
        ]