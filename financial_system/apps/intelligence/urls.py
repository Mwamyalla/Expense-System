from django.urls import path

from .views import intelligence_dashboard_view

app_name = "intelligence"

urlpatterns = [
    path("intelligence/", intelligence_dashboard_view, name="dashboard"),
]
