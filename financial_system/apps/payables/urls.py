from django.urls import path

from .views import payable_list_view

app_name = "payables"

urlpatterns = [path("payables/", payable_list_view, name="list")]
