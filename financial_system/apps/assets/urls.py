from django.urls import path

from .views import asset_list_view

app_name = "assets"

urlpatterns = [path("assets/", asset_list_view, name="list")]
