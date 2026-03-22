from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import PettyCashAccount, PettyCashRequest, PettyCashReplenishment
from .forms import PettyCashAccountForm, PettyCashRequestForm, PettyCashRetireForm, PettyCashReplenishmentForm
from apps.transactions.models import Transaction


@login_required
def account_list(request):
    accounts = PettyCashAccount.objects.all()
    if request.user.company:
        accounts = accounts.filter(company=request.user.company)
    return render(request, 'pettycash/account_list.html', {'accounts': accounts})


@login_required
def account_detail(request, pk):
    account = get_object_or_404(PettyCashAccount, pk=pk)
    requests = account.requests.all()[:50]
    return render(request, 'pettycash/account_detail.html', {'account': account, 'requests': requests})


@login_required
def request_create(request):
    form = PettyCashRequestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        pc_request = form.save(commit=False)
        pc_request.requested_by = request.user
        pc_request.save()
        messages.success(request, 'Petty cash requested successfully.')
        return redirect('pettycash:request_detail', pk=pc_request.pk)
    return render(request, 'pettycash/request_form.html', {'form': form, 'title': 'Request Petty Cash'})


@login_required
def request_detail(request, pk):
    pc_request = get_object_or_404(PettyCashRequest, pk=pk)
    return render(request, 'pettycash/request_detail.html', {'request': pc_request})


@login_required
def request_issue(request, pk):
    pc_request = get_object_or_404(PettyCashRequest, pk=pk)
    
    if request.method == 'POST':
        # Admin / Manager issues the cash
        pc_request.status = PettyCashRequest.STATUS_ISSUED
        pc_request.issued_at = timezone.now()
        pc_request.amount_issued = pc_request.amount_requested
        pc_request.approved_by = request.user
        pc_request.approved_at = timezone.now()
        
        # Deduct from petty cash balance
        account = pc_request.account
        account.current_balance -= pc_request.amount_issued
        account.save()
        
        pc_request.save()
        messages.success(request, f'Cash issued for request {pc_request.pk}.')
    return redirect('pettycash:request_detail', pk=pk)


@login_required
def request_retire(request, pk):
    pc_request = get_object_or_404(PettyCashRequest, pk=pk)
    if pc_request.status != PettyCashRequest.STATUS_ISSUED:
        messages.error(request, 'Only issued requests can be retired.')
        return redirect('pettycash:request_detail', pk=pk)
        
    form = PettyCashRetireForm(request.POST or None, instance=pc_request)
    if request.method == 'POST' and form.is_valid():
        pc = form.save(commit=False)
        pc.status = PettyCashRequest.STATUS_RETIRED
        pc.retired_at = timezone.now()
        
        # If they spent less than issued, refund the float
        if pc.amount_retired < pc.amount_issued:
            refund = pc.amount_issued - pc.amount_retired
            pc.account.current_balance += refund
            pc.account.save()
            messages.info(request, f'Refunded {refund:,.2f} to float.')
            
        # Create expenditure transaction
        tx = Transaction.objects.create(
            transaction_type=Transaction.PETTY_CASH_ISSUE,
            amount=pc.amount_retired,
            account=None,  # No primary bank account, it's from petty cash float
            category=pc.category,
            date=pc.issued_at.date() if pc.issued_at else timezone.now().date(),
            description=f"Petty cash retirement: {pc.purpose}",
            status=Transaction.POSTED,
            created_by=pc.requested_by,
            posted_at=timezone.now(),
        )
        pc.transaction = tx
        pc.save()
        
        messages.success(request, 'Petty cash retired successfully.')
        return redirect('pettycash:request_detail', pk=pk)
        
    return render(request, 'pettycash/request_retire.html', {'form': form, 'request': pc_request})


@login_required
def replenish_account(request, pk):
    account = get_object_or_404(PettyCashAccount, pk=pk)
    form = PettyCashReplenishmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        replenishment = form.save(commit=False)
        replenishment.account = account
        funding_acc = form.cleaned_data['funding_account']
        
        # Deduct from funding, add to petty cash float
        funding_acc.current_balance -= replenishment.amount
        funding_acc.save()
        
        account.current_balance += replenishment.amount
        account.save()
        
        # Record transfer transaction
        tx = Transaction.objects.create(
            transaction_type=Transaction.TRANSFER,
            amount=replenishment.amount,
            account=funding_acc,
            date=replenishment.date,
            description=f"Petty Cash Replenishment for {account.name}. {replenishment.notes}",
            status=Transaction.POSTED,
            created_by=request.user,
            posted_at=timezone.now()
        )
        replenishment.source_transaction = tx
        replenishment.save()
        
        messages.success(request, f'Petty cash float replenished by {replenishment.amount:,.2f}.')
        return redirect('pettycash:account_detail', pk=pk)
        
    return render(request, 'pettycash/replenish_form.html', {'form': form, 'account': account})
