from django.urls import path

from .views import account_list_view

app_name = "accounts"

urlpatterns = [
    path("accounts/", account_list_view, name="accounts"),
]
