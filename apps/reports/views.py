from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from apps.transactions.models import Transaction
from apps.categories.models import Category


@login_required
def report_dashboard(request):
    return render(request, 'reports/dashboard.html')


@login_required
def income_summary(request):
    user = request.user
    txs = Transaction.objects.filter(
        transaction_type__in=['income', 'receivable_payment', 'reimbursement'],
        status='posted',
        is_deleted=False
    )
    if user.is_personal:
        txs = txs.filter(created_by=user)
    elif user.company:
        txs = txs.filter(company=user.company)
        
    summary_by_category = txs.values('category__name').annotate(total=Sum('amount')).order_by('-total')
    total_income = txs.aggregate(t=Sum('amount'))['t'] or 0
    
    return render(request, 'reports/income_summary.html', {
        'summary': summary_by_category,
        'total': total_income
    })


@login_required
def expense_summary(request):
    user = request.user
    txs = Transaction.objects.filter(
        transaction_type__in=['expense', 'payable_settlement', 'petty_cash_issue'],
        status='posted',
        is_deleted=False
    )
    if user.is_personal:
        txs = txs.filter(created_by=user)
    elif user.company:
        txs = txs.filter(company=user.company)
        
    summary_by_category = txs.values('category__name').annotate(total=Sum('amount')).order_by('-total')
    total_expense = txs.aggregate(t=Sum('amount'))['t'] or 0
    
    return render(request, 'reports/expense_summary.html', {
        'summary': summary_by_category,
        'total': total_expense
    })
