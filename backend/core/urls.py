from django.urls import path
from . import views

urlpatterns = [
    path('upload/sap/', views.upload_sap),
    path('upload/utility/', views.upload_utility),
    path('upload/travel/', views.upload_travel),
    path('records/', views.get_records),
    path('review/<int:record_id>/', views.update_review_status),
    path('dashboard/', views.dashboard_summary),
]