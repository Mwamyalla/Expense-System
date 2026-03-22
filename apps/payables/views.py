from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Payable, PayablePayment
from .forms import PayableForm, PayablePaymentForm
from apps.transactions.models import Transaction


@login_required
def payable_list(request):
    payables = Payable.objects.all()
    user = request.user
    if user.is_personal:
        payables = payables.none()
    elif user.company:
        payables = payables.filter(company=user.company)
    
    return render(request, 'payables/payable_list.html', {'payables': payables})


@login_required
def payable_create(request):
    form = PayableForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        payable = form.save(commit=False)
        payable.status = Payable.STATUS_ENTERED
        payable.save()
        messages.success(request, f'Payable bill {payable.bill_number} entered.')
        return redirect('payables:payable_detail', pk=payable.pk)
    return render(request, 'payables/payable_form.html', {'form': form, 'title': 'Enter Vendor Bill'})


@login_required
def payable_detail(request, pk):
    payable = get_object_or_404(Payable, pk=pk)
    payments = payable.payment_records.all()
    
    payment_form = None
    if payable.balance > 0 and payable.status != Payable.STATUS_CANCELLED:
        payment_form = PayablePaymentForm(
            request.POST or None, 
            user=request.user, 
            max_amount=payable.balance
        )
        if request.method == 'POST' and payment_form.is_valid():
            payment = payment_form.save(commit=False)
            account = payment_form.cleaned_data['account']
            
            # Create the actual transaction
            tx = Transaction.objects.create(
                transaction_type=Transaction.PAYABLE_SETTLEMENT,
                amount=payment.amount,
                account=account,
                category=payable.category,
                date=payment.date,
                description=f"Settlement for vendor bill {payable.bill_number}. {payment.notes}",
                reference=payment.reference,
                payable=payable,
                status=Transaction.POSTED,
                created_by=request.user,
                posted_at=timezone.now(),
                company=payable.company
            )
            
            payment.payable = payable
            payment.transaction = tx
            payment.save()
            
            messages.success(request, f'Payment of {payment.amount:,.2f} recorded.')
            return redirect('payables:payable_detail', pk=pk)
            
    return render(request, 'payables/payable_detail.html', {
        'payable': payable,
        'payments': payments,
        'payment_form': payment_form
    })


@login_required
def payable_edit(request, pk):
    payable = get_object_or_404(Payable, pk=pk)
    if payable.status != Payable.STATUS_DRAFT and payable.status != Payable.STATUS_ENTERED:
        messages.error(request, 'Only draft or unpaid entered bills can be edited.')
        return redirect('payables:payable_detail', pk=pk)
        
    form = PayableForm(request.POST or None, instance=payable)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Vendor bill updated.')
        return redirect('payables:payable_detail', pk=pk)
    return render(request, 'payables/payable_form.html', {'form': form, 'title': 'Edit Vendor Bill', 'object': payable})
