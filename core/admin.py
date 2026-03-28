from django.contrib import admin
from .models import (
    ContactMessage,
    ImpactStat,
    SiteImpact,
    CollectionPoint,
    Complaint,
    WasteRecord,
    Service,
    Request,
    Location,
)

admin.site.register(ContactMessage)
admin.site.register(CollectionPoint)
admin.site.register(WasteRecord)
admin.site.register(Service)


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "urgency", "status", "created_at")
    list_filter = ("status", "category", "urgency")
    search_fields = ("title", "description", "address")


@admin.register(ImpactStat)
class ImpactStatAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "value")
    list_editable = ("title", "value")
    ordering = ("order",)


@admin.register(SiteImpact)
class SiteImpactAdmin(admin.ModelAdmin):
    list_display = ("tons_recycled", "collection_points", "active_users", "waste_diversion_rate", "updated_at")


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "category", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title",)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "location_type", "address", "is_open", "is_active")
    list_filter = ("location_type", "is_open", "is_active")
    search_fields = ("name", "address")