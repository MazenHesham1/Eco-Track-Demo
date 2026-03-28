import uuid

from django.db import models
from django.conf import settings

class ContactMessage(models.Model):

    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('READ', 'Read'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)

    subject = models.CharField(max_length=150)
    message = models.TextField()

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='NEW')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.subject}"

class ImpactStat(models.Model):
    title = models.CharField(max_length=100)
    value = models.CharField(max_length=20)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.title} ({self.value})"


class SiteImpact(models.Model):
    tons_recycled = models.PositiveIntegerField(default=0)
    collection_points = models.PositiveIntegerField(default=0)
    active_users = models.PositiveIntegerField(default=0)
    waste_diversion_rate = models.PositiveIntegerField(default=0)  

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Site Impact Stats"

class CollectionPoint(models.Model):
    name = models.CharField(max_length=120)
    address = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class WasteRecord(models.Model):

    WASTE_TYPES = [
        ("organic", "Organic"),
        ("plastic", "Plastic"),
        ("paper", "Paper"),
        ("glass", "Glass"),
        ("metal", "Metal"),
    ]

    waste_type = models.CharField(max_length=20, choices=WASTE_TYPES)
    quantity_kg = models.PositiveIntegerField(default=0)
    is_recycled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"{self.waste_type} - {self.quantity_kg} kg"
class Service(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    hero_image = models.ImageField(upload_to='services/',blank=True,null=True)
    icon = models.ImageField(upload_to='services/icons/',blank=True,null=True)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title

class Request(models.Model):

    STATUS_CHOICES = [
        ("NEW", "New"),
        ("IN_PROGRESS", "In Progress"),
        ("RESOLVED", "Resolved"),
    ]

    title = models.CharField(max_length=150)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    category = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Location(models.Model):
    LOCATION_TYPES = [
        ("recycling", "Recycling Center"),
        ("collection", "Collection Point"),
        ("dropoff", "Special Drop-off Zone"),
    ]

    name = models.CharField(max_length=150)
    location_type = models.CharField(max_length=20, choices=LOCATION_TYPES)
    address = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()
    opening_hours = models.CharField(max_length=100, blank=True, null=True)
    is_open = models.BooleanField(default=True)
    materials = models.TextField(blank=True, null=True, help_text="Comma separated values")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
import uuid
from django.db import models
from django.conf import settings

def generate_complaint_id():
    return str(uuid.uuid4())

class Complaint(models.Model):
    STATUS_CHOICES = [
        ("NEW", "New"),
        ("IN_PROGRESS", "In Progress"),
        ("RESOLVED", "Resolved"),
    ]

    CATEGORY_CHOICES = [
        ("air_pollution", "Air Pollution"),
        ("water_pollution", "Water Pollution"),
        ("noise_pollution", "Noise Pollution"),
        ("waste_dumping", "Waste Dumping"),
        ("illegal_burning", "Illegal Burning"),
        ("other", "Other"),
    ]

    URGENCY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
        ("critical", "Critical"),
    ]

    complaint_id = models.CharField(
    max_length=36,
    default=generate_complaint_id,
    editable=False,
    unique=True
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="complaints",
        null=True,
        blank=True
    )

    title = models.CharField(max_length=150)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES)

    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    address = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    image = models.ImageField(upload_to="complaints/", blank=True, null=True)

    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="NEW")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    admin_note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.complaint_id} — {self.title}"

    class Meta:
        ordering = ["-created_at"]

class ComplaintImage(models.Model):
    complaint = models.ForeignKey(
        Complaint,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="complaints/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.complaint.complaint_id}"