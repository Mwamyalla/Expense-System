from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.transactions.models import Transaction
from apps.transactions.forms import TransactionForm
from django.utils import timezone


@login_required
def expense_list(request):
    transactions = Transaction.objects.filter(
        transaction_type__in=['expense', 'payable_settlement', 'petty_cash_issue'],
        is_deleted=False
    ).select_related('account', 'category', 'created_by')
    if request.user.is_personal:
        transactions = transactions.filter(created_by=request.user)
    return render(request, 'expenses/expense_list.html', {'transactions': transactions})


@login_required
def expense_create(request):
    form = TransactionForm(request.POST or None, user=request.user, transaction_type='expense')
    if request.method == 'POST' and form.is_valid():
        tx = form.save(commit=False)
        tx.transaction_type = 'expense'
        tx.created_by = request.user
        tx.status = Transaction.POSTED
        tx.posted_at = timezone.now()
        tx.save()
        messages.success(request, f'Expense {tx.reference} recorded.')
        return redirect('expenses:expense_list')
    return render(request, 'expenses/expense_form.html', {'form': form, 'title': 'Record Expense'})
