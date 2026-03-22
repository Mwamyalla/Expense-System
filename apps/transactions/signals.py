from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone


@receiver(post_save, sender='transactions.Transaction')
def update_account_balance(sender, instance, created, **kwargs):
    """Update account balance when a transaction is posted."""
    if instance.status == 'posted':
        account = instance.account
        # Recalculate balance from scratch to keep it accurate
        from apps.transactions.models import Transaction
        from django.db.models import Sum

        income_types = ['income', 'receivable_payment', 'reimbursement', 'transfer']
        expense_types = ['expense', 'petty_cash_issue', 'payable_settlement']

        income_total = Transaction.objects.filter(
            account=account, status='posted', transaction_type__in=income_types, is_deleted=False
        ).aggregate(total=Sum('amount'))['total'] or 0

        expense_total = Transaction.objects.filter(
            account=account, status='posted', transaction_type__in=expense_types, is_deleted=False
        ).aggregate(total=Sum('amount'))['total'] or 0

        account.current_balance = account.opening_balance + income_total - expense_total
        account.save(update_fields=['current_balance'])

        # Update budget usage
        if instance.transaction_type == 'expense' and instance.category:
            update_budget_usage(instance)

        # Create audit log
        create_audit_log(instance)


def update_budget_usage(transaction):
    """Update matching budget line usage after expense is posted."""
    try:
        from apps.budgets.models import BudgetLine
        from django.db.models import Q

        lines = BudgetLine.objects.filter(
            category=transaction.category,
            budget__is_deleted=False,
        )
        if transaction.date:
            lines = lines.filter(
                budget__start_date__lte=transaction.date,
                budget__end_date__gte=transaction.date,
            )

        for line in lines:
            line.refresh_spent()
    except Exception:
        pass


def create_audit_log(transaction):
    """Create an audit log entry when a transaction is posted."""
    try:
        from apps.audits.models import AuditLog
        AuditLog.objects.create(
            user=transaction.created_by,
            action='POSTED',
            model_name='Transaction',
            object_id=str(transaction.pk),
            description=f"Transaction {transaction.reference} posted — {transaction.get_transaction_type_display()} {transaction.amount:,.2f}",
        )
    except Exception:
        pass
