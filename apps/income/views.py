from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.transactions.models import Transaction
from apps.transactions.forms import TransactionForm
from django.utils import timezone


@login_required
def income_list(request):
    transactions = Transaction.objects.filter(
        transaction_type__in=['income', 'receivable_payment', 'reimbursement'],
        is_deleted=False
    ).select_related('account', 'category', 'created_by')
    if request.user.is_personal:
        transactions = transactions.filter(created_by=request.user)
    return render(request, 'income/income_list.html', {'transactions': transactions})


@login_required
def income_create(request):
    form = TransactionForm(request.POST or None, user=request.user, transaction_type='income')
    if request.method == 'POST' and form.is_valid():
        tx = form.save(commit=False)
        tx.transaction_type = 'income'
        tx.created_by = request.user
        tx.status = Transaction.POSTED
        tx.posted_at = timezone.now()
        tx.save()
        messages.success(request, f'Income {tx.reference} recorded.')
        return redirect('income:income_list')
    return render(request, 'income/income_form.html', {'form': form, 'title': 'Record Income'})
