from django.urls import path
from core import views


urlpatterns = [
    path('', views.home_view, name='home'),
    path('contact/', views.contact_view, name='contact'),
    path('contact/success/<int:pk>/', views.contact_success_view, name='contact_success'),
    path('services/', views.services_list_view, name='services'),
    path('services/waste/', views.service_waste_view, name='waste_service'),
    path('services/recycling/', views.service_recycling_view, name='recycling_service'),
    path('services/<slug:slug>/', views.service_detail_view, name='service_detail'),
    path('about/', views.about_view, name='about'),
    path('reports/', views.reports_page, name='reports'),
    path('api/reports/', views.reports_api, name='reports_api'),
    path('map/', views.map_view, name='map'),
    path("report-issue/", views.report_issue, name="report_issue"),
    path("my-complaints/", views.my_complaints, name="my_complaints"),
    path("my-complaints/<str:complaint_id>/", views.track_complaint_detail, name="track_complaint_detail"),
    path("my-complaints/<str:complaint_id>/edit/", views.edit_complaint, name="edit_complaint"),
    path("admin-dashboard/complaints/", views.manage_complaints, name="manage_complaints"),
    path("admin-dashboard/complaints/<str:complaint_id>/", views.admin_complaint_review, name="admin_complaint_review"),
]