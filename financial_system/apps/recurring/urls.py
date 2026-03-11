from django.urls import path

from .views import recurring_list_view

app_name = "recurring"

urlpatterns = [path("recurring/", recurring_list_view, name="list")]
