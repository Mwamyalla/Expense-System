from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import TimeStampedModel, ActiveManager

User = get_user_model()


class Transaction(TimeStampedModel):
    # Transaction types
    INCOME = 'income'
    EXPENSE = 'expense'
    TRANSFER = 'transfer'
    ADJUSTMENT = 'adjustment'
    RECEIVABLE_PAYMENT = 'receivable_payment'
    PAYABLE_SETTLEMENT = 'payable_settlement'
    PETTY_CASH_ISSUE = 'petty_cash_issue'
    REIMBURSEMENT = 'reimbursement'

    TRANSACTION_TYPES = [
        (INCOME, 'Income'),
        (EXPENSE, 'Expense'),
        (TRANSFER, 'Transfer'),
        (ADJUSTMENT, 'Adjustment'),
        (RECEIVABLE_PAYMENT, 'Receivable Payment'),
        (PAYABLE_SETTLEMENT, 'Payable Settlement'),
        (PETTY_CASH_ISSUE, 'Petty Cash Issue'),
        (REIMBURSEMENT, 'Reimbursement'),
    ]

    # Statuses
    DRAFT = 'draft'
    SUBMITTED = 'submitted'
    UNDER_REVIEW = 'under_review'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    POSTED = 'posted'
    CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (DRAFT, 'Draft'),
        (SUBMITTED, 'Submitted'),
        (UNDER_REVIEW, 'Under Review'),
        (APPROVED, 'Approved'),
        (REJECTED, 'Rejected'),
        (POSTED, 'Posted'),
        (CANCELLED, 'Cancelled'),
    ]

    transaction_type = models.CharField(max_length=30, choices=TRANSACTION_TYPES, default=EXPENSE)
    reference = models.CharField(max_length=50, blank=True, unique=True, null=True)
    date = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    description = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    # Foreign keys
    account = models.ForeignKey('accounts.Account', on_delete=models.PROTECT, related_name='transactions_from')
    category = models.ForeignKey('categories.Category', on_delete=models.SET_NULL, null=True, blank=True, related_name='transactions')
    company = models.ForeignKey('companies.Company', on_delete=models.SET_NULL, null=True, blank=True, related_name='transactions')
    branch = models.ForeignKey('companies.Branch', on_delete=models.SET_NULL, null=True, blank=True, related_name='transactions')
    department = models.ForeignKey('companies.Department', on_delete=models.SET_NULL, null=True, blank=True, related_name='transactions')
    project = models.ForeignKey('companies.Project', on_delete=models.SET_NULL, null=True, blank=True, related_name='transactions')

    # Status and workflow
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=DRAFT)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_transactions')
    approved_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_transactions')
    posted_at = models.DateTimeField(null=True, blank=True)

    # For payables/receivables linkage
    payable = models.ForeignKey('payables.Payable', on_delete=models.SET_NULL, null=True, blank=True, related_name='payments')
    receivable = models.ForeignKey('receivables.Receivable', on_delete=models.SET_NULL, null=True, blank=True, related_name='payments')

    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"[{self.get_transaction_type_display()}] {self.reference or self.pk} — {self.amount:,.2f}"

    def save(self, *args, **kwargs):
        if not self.reference:
            import uuid
            prefix = self.transaction_type[:3].upper()
            self.reference = f"{prefix}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    @property
    def is_income(self):
        return self.transaction_type in [self.INCOME, self.RECEIVABLE_PAYMENT, self.REIMBURSEMENT]

    @property
    def is_debit(self):
        return self.transaction_type in [self.EXPENSE, self.PETTY_CASH_ISSUE, self.PAYABLE_SETTLEMENT]

    def get_status_color(self):
        colors = {
            'draft': 'secondary', 'submitted': 'info', 'under_review': 'warning',
            'approved': 'success', 'rejected': 'danger', 'posted': 'primary', 'cancelled': 'dark',
        }
        return colors.get(self.status, 'secondary')

    def get_type_color(self):
        colors = {
            'income': 'success', 'expense': 'danger', 'transfer': 'info',
            'adjustment': 'warning', 'receivable_payment': 'success',
            'payable_settlement': 'danger', 'petty_cash_issue': 'warning', 'reimbursement': 'info',
        }
        return colors.get(self.transaction_type, 'secondary')


class TransactionAttachment(models.Model):
    transaction = models.ForeignKey(Transaction, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='transaction_attachments/%Y/%m/')
    file_name = models.CharField(max_length=200, blank=True)
    description = models.CharField(max_length=200, blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attachment for {self.transaction.reference}"

    def save(self, *args, **kwargs):
        if not self.file_name and self.file:
            self.file_name = self.file.name.split('/')[-1]
        super().save(*args, **kwargs)
