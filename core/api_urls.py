from django.urls import path
from .api_views import ContactCreateAPIView, ContactDetailAPIView, ReportsAPIView, locations_api , reports_charts_api, recent_activities_api

urlpatterns = [
    path("contact/", ContactCreateAPIView.as_view(), name="api_contact_create"),
    path("contact/<int:pk>/", ContactDetailAPIView.as_view(), name="api_contact_detail"),
    path("reports/", ReportsAPIView.as_view(), name="api_reports"),
    path("reports/charts/", reports_charts_api, name="reports_charts_api"),
    path("reports/activities/", recent_activities_api, name="recent_activities_api"),
    path("locations/", locations_api, name="locations_api"),
]