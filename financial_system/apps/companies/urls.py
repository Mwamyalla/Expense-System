from django.urls import path

from .views import branch_list_view, company_list_view

app_name = "companies"

urlpatterns = [
    path("companies/", company_list_view, name="companies"),
    path("branches/", branch_list_view, name="branches"),
]
