from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import TimeStampedModel, ActiveManager

User = get_user_model()


class PettyCashAccount(TimeStampedModel):
    name = models.CharField(max_length=200)
    custodian = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='managed_petty_cash')
    max_limit = models.DecimalField(max_digits=15, decimal_places=2)
    warning_threshold = models.DecimalField(max_digits=15, decimal_places=2, help_text='Amount below which a replenishment alert is triggered')
    current_balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, null=True, blank=True)
    branch = models.ForeignKey('companies.Branch', on_delete=models.SET_NULL, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    objects = ActiveManager()
    all_objects = models.Manager()

    def __str__(self):
        return f"{self.name} (Bal: {self.current_balance:,.2f})"


class PettyCashRequest(TimeStampedModel):
    STATUS_PENDING = 'pending'
    STATUS_APPROVED = 'approved'
    STATUS_ISSUED = 'issued'
    STATUS_RETIRED = 'retired'
    STATUS_REJECTED = 'rejected'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending Approval'),
        (STATUS_APPROVED, 'Approved'),
        (STATUS_ISSUED, 'Cash Issued'),
        (STATUS_RETIRED, 'Retired / Reconciled'),
        (STATUS_REJECTED, 'Rejected'),
    ]

    account = models.ForeignKey(PettyCashAccount, on_delete=models.CASCADE, related_name='requests')
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='petty_cash_requests')
    amount_requested = models.DecimalField(max_digits=10, decimal_places=2)
    amount_issued = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    amount_retired = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    purpose = models.TextField()
    category = models.ForeignKey('categories.Category', on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_petty_cash')
    approved_at = models.DateTimeField(null=True, blank=True)
    
    issued_at = models.DateTimeField(null=True, blank=True)
    retired_at = models.DateTimeField(null=True, blank=True)

    transaction = models.OneToOneField('transactions.Transaction', on_delete=models.SET_NULL, null=True, blank=True, help_text='Transaction generated upon issuance')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Req {self.pk} by {self.requested_by.username} — {self.amount_requested:,.2f}"


class PettyCashReplenishment(TimeStampedModel):
    account = models.ForeignKey(PettyCashAccount, on_delete=models.CASCADE, related_name='replenishments')
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    date = models.DateField()
    source_transaction = models.OneToOneField('transactions.Transaction', on_delete=models.SET_NULL, null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Replenishment of {self.amount:,.2f} to {self.account.name}"
