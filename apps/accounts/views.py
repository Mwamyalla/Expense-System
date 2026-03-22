from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Account
from .forms import AccountForm, TransferForm


@login_required
def account_list(request):
    user = request.user
    if user.is_personal:
        accounts = Account.objects.filter(owner=user)
    else:
        qs = Account.objects.all()
        if user.company:
            qs = qs.filter(company=user.company)
        accounts = qs
    total_balance = sum(a.current_balance for a in accounts)
    return render(request, 'accounts/account_list.html', {'accounts': accounts, 'total_balance': total_balance})


@login_required
def account_create(request):
    form = AccountForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        account = form.save(commit=False)
        if request.user.is_personal:
            account.owner = request.user
        account.current_balance = account.opening_balance
        account.save()
        messages.success(request, f'Account "{account.name}" created successfully.')
        return redirect('accounts:account_list')
    return render(request, 'accounts/account_form.html', {'form': form, 'title': 'New Account'})


@login_required
def account_edit(request, pk):
    account = get_object_or_404(Account, pk=pk)
    form = AccountForm(request.POST or None, request.FILES or None, instance=account)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'Account "{account.name}" updated.')
        return redirect('accounts:account_list')
    return render(request, 'accounts/account_form.html', {'form': form, 'title': 'Edit Account', 'object': account})


@login_required
def account_detail(request, pk):
    account = get_object_or_404(Account, pk=pk)
    transactions = account.transactions_from.select_related('category', 'created_by').order_by('-date')[:50]
    return render(request, 'accounts/account_detail.html', {'account': account, 'transactions': transactions})


@login_required
def account_transfer(request):
    form = TransferForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        from_acc = form.cleaned_data['from_account']
        to_acc = form.cleaned_data['to_account']
        amount = form.cleaned_data['amount']
        date = form.cleaned_data['date']
        desc = form.cleaned_data.get('description', '')

        from_acc.current_balance -= amount
        to_acc.current_balance += amount
        from_acc.save()
        to_acc.save()

        # Create transaction records
        from apps.transactions.models import Transaction
        Transaction.objects.create(
            transaction_type=Transaction.TRANSFER,
            amount=amount,
            account=from_acc,
            date=date,
            description=f"Transfer to {to_acc.name}. {desc}",
            status=Transaction.POSTED,
            created_by=request.user,
        )
        Transaction.objects.create(
            transaction_type=Transaction.TRANSFER,
            amount=amount,
            account=to_acc,
            date=date,
            description=f"Transfer from {from_acc.name}. {desc}",
            status=Transaction.POSTED,
            created_by=request.user,
        )

        messages.success(request, f'Transfer of {amount:,.2f} completed.')
        return redirect('accounts:account_list')
    return render(request, 'accounts/transfer_form.html', {'form': form, 'title': 'Transfer Between Accounts'})
