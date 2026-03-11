from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from apps.transactions.models import Transaction


@login_required
def reports_dashboard_view(request):
    totals = (
        Transaction.objects.values("transaction_type")
        .annotate(total=Sum("amount"))
        .order_by("transaction_type")
    )
    totals_by_type = {row["transaction_type"]: row["total"] for row in totals}

    context = {
        "income_total": totals_by_type.get(Transaction.TransactionType.INCOME, 0),
        "expense_total": totals_by_type.get(Transaction.TransactionType.EXPENSE, 0),
        "transfer_total": totals_by_type.get(Transaction.TransactionType.TRANSFER, 0),
        "adjustment_total": totals_by_type.get(Transaction.TransactionType.ADJUSTMENT, 0),
    }
    return render(request, "reports/dashboard.html", context)
