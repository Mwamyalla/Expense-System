from django.urls import path

from .views import reconciliation_list_view

app_name = "reconciliations"

urlpatterns = [path("reconciliations/", reconciliation_list_view, name="list")]
