from rest_framework import serializers
from .models import ContactMessage
from .models import Location

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["id", "full_name", "email", "phone", "subject", "message", "status", "created_at"]
        read_only_fields = ["id", "status", "created_at"]




class LocationSerializer(serializers.ModelSerializer):
    type_label = serializers.CharField(source="get_location_type_display", read_only=True)
    materials_list = serializers.SerializerMethodField()

    class Meta:
        model = Location
        fields = [
            "id",
            "name",
            "location_type",
            "type_label",
            "address",
            "latitude",
            "longitude",
            "opening_hours",
            "is_open",
            "materials",
            "materials_list",
        ]

    def get_materials_list(self, obj):
        if not obj.materials:
            return []
        return [item.strip() for item in obj.materials.split(",") if item.strip()]