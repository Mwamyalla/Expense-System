from django.urls import path

from .views import liability_list_view

app_name = "liabilities"

urlpatterns = [path("liabilities/", liability_list_view, name="list")]
