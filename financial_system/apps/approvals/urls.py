from django.urls import path

from .views import approval_list_view

app_name = "approvals"

urlpatterns = [path("approvals/", approval_list_view, name="list")]
