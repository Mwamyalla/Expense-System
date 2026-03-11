from django.urls import path

from .views import category_list_view

app_name = "categories"

urlpatterns = [
    path("categories/", category_list_view, name="categories"),
]
