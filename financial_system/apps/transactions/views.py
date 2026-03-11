from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TransactionForm
from .models import Transaction


@login_required
def transaction_list_view(request, forced_type=None):
    queryset = Transaction.objects.select_related("account", "category", "created_by")

    tx_type = forced_type or request.GET.get("type")
    query = request.GET.get("q")

    if tx_type:
        queryset = queryset.filter(transaction_type=tx_type)
    if query:
        queryset = queryset.filter(
            Q(description__icontains=query)
            | Q(category__name__icontains=query)
            | Q(account__name__icontains=query)
        )

    context = {
        "transactions": queryset,
        "selected_type": tx_type or "",
        "search_query": query or "",
    }
    return render(request, "transactions/transaction_list.html", context)


@login_required
def transaction_create_view(request):
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.created_by = request.user
            transaction.save()
            return redirect("transactions:detail", transaction_id=transaction.id)
    else:
        form = TransactionForm()

    return render(request, "transactions/transaction_form.html", {"form": form})


@login_required
def transaction_detail_view(request, transaction_id):
    transaction = get_object_or_404(
        Transaction.objects.select_related("account", "category", "created_by"),
        id=transaction_id,
    )
    return render(request, "transactions/transaction_detail.html", {"transaction": transaction})


@login_required
def income_list_view(request):
    return transaction_list_view(request, forced_type=Transaction.TransactionType.INCOME)


@login_required
def expense_list_view(request):
    return transaction_list_view(request, forced_type=Transaction.TransactionType.EXPENSE)
