from django.urls import path

from .views import budget_list_view

app_name = "budgets"

urlpatterns = [path("budgets/", budget_list_view, name="list")]
