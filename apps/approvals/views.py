from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from apps.transactions.models import Transaction
from .models import ApprovalRequest, ApprovalStep
from .forms import ApprovalActionForm


@login_required
def approval_list(request):
    requests = ApprovalRequest.objects.select_related('transaction', 'submitted_by').all()
    user = request.user
    
    if user.is_personal:
        requests = requests.filter(submitted_by=user)
    elif user.role == 'staff':
        requests = requests.filter(submitted_by=user)
    elif user.role == 'accountant':
        # Accountants see submitted to verify
        pass
    
    return render(request, 'approvals/approval_list.html', {'requests': requests})


@login_required
def approval_detail(request, pk):
    approval_request = get_object_or_404(ApprovalRequest, pk=pk)
    steps = approval_request.steps.select_related('actor').all()
    
    form = ApprovalActionForm(request.POST or None, user=request.user, current_status=approval_request.status)
    if request.method == 'POST' and form.is_valid():
        action = form.cleaned_data['action']
        comment = form.cleaned_data['comment']
        
        step = form.save(commit=False)
        step.request = approval_request
        step.actor = request.user
        step.save()
        
        tx = approval_request.transaction
        
        if action == 'verify':
            approval_request.status = ApprovalRequest.STATUS_VERIFIED
            tx.status = Transaction.UNDER_REVIEW
        elif action == 'approve':
            approval_request.status = ApprovalRequest.STATUS_APPROVED
            tx.status = Transaction.APPROVED
            tx.approved_by = request.user
            tx.approved_at = timezone.now()
        elif action == 'reject':
            approval_request.status = ApprovalRequest.STATUS_REJECTED
            tx.status = Transaction.REJECTED
        elif action == 'return':
            approval_request.status = ApprovalRequest.STATUS_DRAFT
            tx.status = Transaction.DRAFT
            
        approval_request.save()
        tx.save()
        
        messages.success(request, f'Request actioned: {step.get_action_display()}')
        return redirect('approvals:approval_detail', pk=pk)
        
    return render(request, 'approvals/approval_detail.html', {
        'request': approval_request,
        'steps': steps,
        'form': form
    })


@login_required
def submit_request(request, tx_id):
    tx = get_object_or_404(Transaction, pk=tx_id)
    if tx.status == Transaction.DRAFT and tx.created_by == request.user:
        if request.method == 'POST':
            approval_req, created = ApprovalRequest.objects.get_or_create(
                transaction=tx,
                defaults={'submitted_by': request.user, 'status': ApprovalRequest.STATUS_DRAFT}
            )
            approval_req.status = ApprovalRequest.STATUS_SUBMITTED
            approval_req.submitted_at = timezone.now()
            approval_req.save()
            
            ApprovalStep.objects.create(
                request=approval_req,
                actor=request.user,
                action=ApprovalStep.ACTION_SUBMIT,
                comment="Submitted for approval"
            )
            
            tx.status = Transaction.SUBMITTED
            tx.save()
            
            messages.success(request, f'Transaction {tx.reference} submitted for approval.')
    return redirect('transactions:transaction_detail', pk=tx_id)
