from django.urls import path

from .views import receivable_list_view

app_name = "receivables"

urlpatterns = [path("receivables/", receivable_list_view, name="list")]
