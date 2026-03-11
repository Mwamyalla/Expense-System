from django.urls import path

from .views import (
    expense_list_view,
    income_list_view,
    transaction_create_view,
    transaction_detail_view,
    transaction_list_view,
)

app_name = "transactions"

urlpatterns = [
    path("transactions/", transaction_list_view, name="list"),
    path("transactions/create/", transaction_create_view, name="create"),
    path("transactions/<int:transaction_id>/", transaction_detail_view, name="detail"),
    path("income/", income_list_view, name="income"),
    path("expenses/", expense_list_view, name="expenses"),
]
