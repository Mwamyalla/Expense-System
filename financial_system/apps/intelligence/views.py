from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from django.shortcuts import render

from apps.transactions.models import Transaction

from .services import detect_outliers, forecast_next_value


@login_required
def intelligence_dashboard_view(request):
    monthly = (
        Transaction.objects.annotate(month=TruncMonth("transaction_date"))
        .values("month", "transaction_type")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    income_series = [float(item["total"]) for item in monthly if item["transaction_type"] == Transaction.TransactionType.INCOME]
    expense_series = [float(item["total"]) for item in monthly if item["transaction_type"] == Transaction.TransactionType.EXPENSE]

    predicted_income = forecast_next_value(income_series)
    predicted_expense = forecast_next_value(expense_series)

    expense_outliers = detect_outliers(expense_series)

    context = {
        "predicted_income": predicted_income,
        "predicted_expense": predicted_expense,
        "monthly_points": len(monthly),
        "anomaly_count": len(expense_outliers),
        "expense_outliers": expense_outliers,
    }
    return render(request, "intelligence/dashboard.html", context)
