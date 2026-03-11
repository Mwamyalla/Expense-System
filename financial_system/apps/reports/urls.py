from django.urls import path

from .views import reports_dashboard_view

app_name = "reports"

urlpatterns = [
    path("reports/", reports_dashboard_view, name="dashboard"),
]
