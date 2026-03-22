from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q, Sum
from django.http import JsonResponse
from .models import Transaction, TransactionAttachment
from .forms import TransactionForm, TransactionAttachmentForm, TransactionFilterForm


@login_required
def transaction_list(request):
    transactions = Transaction.objects.select_related('account', 'category', 'created_by').filter(is_deleted=False)
    user = request.user
    if user.is_personal:
        transactions = transactions.filter(created_by=user)

    # Filter form
    form = TransactionFilterForm(request.GET or None)
    if form.is_valid():
        search = form.cleaned_data.get('search')
        tx_type = form.cleaned_data.get('transaction_type')
        status = form.cleaned_data.get('status')
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')

        if search:
            transactions = transactions.filter(
                Q(reference__icontains=search) | Q(description__icontains=search)
            )
        if tx_type:
            transactions = transactions.filter(transaction_type=tx_type)
        if status:
            transactions = transactions.filter(status=status)
        if date_from:
            transactions = transactions.filter(date__gte=date_from)
        if date_to:
            transactions = transactions.filter(date__lte=date_to)

    total_income = transactions.filter(transaction_type__in=['income', 'receivable_payment', 'reimbursement']).aggregate(t=Sum('amount'))['t'] or 0
    total_expense = transactions.filter(transaction_type__in=['expense', 'petty_cash_issue', 'payable_settlement']).aggregate(t=Sum('amount'))['t'] or 0

    return render(request, 'transactions/transaction_list.html', {
        'transactions': transactions[:100],
        'filter_form': form,
        'total_income': total_income,
        'total_expense': total_expense,
    })


@login_required
def transaction_create(request):
    tx_type = request.GET.get('type', Transaction.EXPENSE)
    form = TransactionForm(request.POST or None, user=request.user, transaction_type=tx_type)
    if request.method == 'POST' and form.is_valid():
        tx = form.save(commit=False)
        tx.created_by = request.user
        tx.status = Transaction.POSTED
        tx.posted_at = timezone.now()
        tx.save()

        # Handle file attachments
        files = request.FILES.getlist('attachments')
        for f in files:
            TransactionAttachment.objects.create(transaction=tx, file=f, uploaded_by=request.user)

        messages.success(request, f'Transaction {tx.reference} created and posted successfully.')
        return redirect('transactions:transaction_detail', pk=tx.pk)
    return render(request, 'transactions/transaction_form.html', {
        'form': form,
        'title': f'New {dict(Transaction.TRANSACTION_TYPES).get(tx_type, "Transaction")}',
        'tx_type': tx_type,
    })


@login_required
def transaction_detail(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    attachments = transaction.attachments.all()
    return render(request, 'transactions/transaction_detail.html', {
        'transaction': transaction,
        'attachments': attachments,
    })


@login_required
def transaction_edit(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if transaction.status == Transaction.POSTED:
        messages.error(request, 'Posted transactions cannot be edited.')
        return redirect('transactions:transaction_detail', pk=pk)
    form = TransactionForm(request.POST or None, instance=transaction, user=request.user)
    if request.method == 'POST' and form.is_valid():
        tx = form.save()
        messages.success(request, f'Transaction {tx.reference} updated.')
        return redirect('transactions:transaction_detail', pk=tx.pk)
    return render(request, 'transactions/transaction_form.html', {'form': form, 'title': 'Edit Transaction', 'object': transaction})


@login_required
def transaction_delete(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        transaction.soft_delete()
        messages.success(request, 'Transaction removed.')
        return redirect('transactions:transaction_list')
    return render(request, 'transactions/transaction_confirm_delete.html', {'object': transaction})


@login_required
def transaction_voucher(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    return render(request, 'transactions/voucher.html', {'transaction': transaction})


@login_required
def attachment_upload(request, pk):
    transaction = get_object_or_404(Transaction, pk=pk)
    if request.method == 'POST':
        form = TransactionAttachmentForm(request.POST, request.FILES)
        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.transaction = transaction
            attachment.uploaded_by = request.user
            attachment.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'file_name': attachment.file_name})
            messages.success(request, 'Attachment uploaded.')
            return redirect('transactions:transaction_detail', pk=pk)
    return redirect('transactions:transaction_detail', pk=pk)
