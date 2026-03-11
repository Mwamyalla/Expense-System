from django.urls import path

from .views import audit_log_list_view

app_name = "audits"

urlpatterns = [path("audits/", audit_log_list_view, name="list")]
