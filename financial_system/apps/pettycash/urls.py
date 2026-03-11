from django.urls import path

from .views import pettycash_list_view

app_name = "pettycash"

urlpatterns = [path("petty-cash/", pettycash_list_view, name="list")]
