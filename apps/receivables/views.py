from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Receivable, ReceivablePayment
from .forms import ReceivableForm, ReceivablePaymentForm
from apps.transactions.models import Transaction


@login_required
def receivable_list(request):
    receivables = Receivable.objects.all()
    user = request.user
    if user.is_personal:
        receivables = receivables.none()  # Personal users don't use receivables
    elif user.company:
        receivables = receivables.filter(company=user.company)
    
    return render(request, 'receivables/receivable_list.html', {'receivables': receivables})


@login_required
def receivable_create(request):
    form = ReceivableForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        receivable = form.save(commit=False)
        receivable.status = Receivable.STATUS_ISSUED
        receivable.save()
        messages.success(request, f'Receivable invoice {receivable.invoice_number} created.')
        return redirect('receivables:receivable_detail', pk=receivable.pk)
    return render(request, 'receivables/receivable_form.html', {'form': form, 'title': 'Create Receivable Invoice'})


@login_required
def receivable_detail(request, pk):
    receivable = get_object_or_404(Receivable, pk=pk)
    payments = receivable.payment_records.all()
    
    payment_form = None
    if receivable.balance > 0 and receivable.status != Receivable.STATUS_CANCELLED:
        payment_form = ReceivablePaymentForm(
            request.POST or None, 
            user=request.user, 
            max_amount=receivable.balance
        )
        if request.method == 'POST' and payment_form.is_valid():
            payment = payment_form.save(commit=False)
            account = payment_form.cleaned_data['account']
            
            # Create the actual transaction
            tx = Transaction.objects.create(
                transaction_type=Transaction.RECEIVABLE_PAYMENT,
                amount=payment.amount,
                account=account,
                category=receivable.category,
                date=payment.date,
                description=f"Payment received for invoice {receivable.invoice_number}. {payment.notes}",
                reference=payment.reference,
                receivable=receivable,
                status=Transaction.POSTED,
                created_by=request.user,
                posted_at=timezone.now(),
                company=receivable.company
            )
            
            payment.receivable = receivable
            payment.transaction = tx
            payment.save()
            
            messages.success(request, f'Payment of {payment.amount:,.2f} recorded.')
            return redirect('receivables:receivable_detail', pk=pk)
            
    return render(request, 'receivables/receivable_detail.html', {
        'receivable': receivable,
        'payments': payments,
        'payment_form': payment_form
    })


@login_required
def receivable_edit(request, pk):
    receivable = get_object_or_404(Receivable, pk=pk)
    if receivable.status != Receivable.STATUS_DRAFT and receivable.status != Receivable.STATUS_ISSUED:
        messages.error(request, 'Only draft or unpaid issued invoices can be edited.')
        return redirect('receivables:receivable_detail', pk=pk)
        
    form = ReceivableForm(request.POST or None, instance=receivable)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Receivable invoice updated.')
        return redirect('receivables:receivable_detail', pk=pk)
    return render(request, 'receivables/receivable_form.html', {'form': form, 'title': 'Edit Invoice', 'object': receivable})
