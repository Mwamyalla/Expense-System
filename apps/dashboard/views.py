from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.transactions.models import Transaction
from apps.accounts.models import Account
from apps.budgets.models import Budget
from django.db.models import Sum


@login_required
def index(request):
    user = request.user
    
    # Common stats
    accounts = Account.objects.filter(is_active=True, is_deleted=False)
    if user.is_personal:
        accounts = accounts.filter(owner=user)
    elif user.company:
        accounts = accounts.filter(company=user.company)
        
    total_balance = sum(a.current_balance for a in accounts)

    # Recent transactions
    recent_txs = Transaction.objects.select_related('category', 'account').filter(is_deleted=False)
    if user.is_personal:
        recent_txs = recent_txs.filter(created_by=user)
    elif user.company:
        recent_txs = recent_txs.filter(company=user.company)
    recent_txs = recent_txs[:10]

    context = {
        'total_balance': total_balance,
        'recent_transactions': recent_txs,
    }

    if user.is_personal:
        return render(request, 'dashboard/personal.html', context)
        
    elif user.role in ['admin', 'manager', 'accountant', 'auditor']:
        # Business specific stats
        from apps.approvals.models import ApprovalRequest
        from apps.receivables.models import Receivable
        from apps.payables.models import Payable
        
        pending_approvals = ApprovalRequest.objects.filter(status__in=['submitted', 'under_review', 'verified']).count()
        overdue_receivables = Receivable.objects.filter(status__in=['issued', 'partial']).count() # Simplification for dashboard
        overdue_payables = Payable.objects.filter(status__in=['entered', 'partial']).count()
        
        context.update({
            'pending_approvals': pending_approvals,
            'overdue_receivables': overdue_receivables,
            'overdue_payables': overdue_payables,
        })
        return render(request, 'dashboard/business.html', context)
        
    elif user.role == 'staff':
        # Staff specific stats (own requests only)
        my_txs = Transaction.objects.filter(created_by=user, is_deleted=False)[:10]
        context['my_transactions'] = my_txs
        return render(request, 'dashboard/staff.html', context)

    return render(request, 'dashboard/personal.html', context)
