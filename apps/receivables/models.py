from django.db import models
from apps.core.models import TimeStampedModel, ActiveManager


class Receivable(TimeStampedModel):
    STATUS_DRAFT = 'draft'
    STATUS_ISSUED = 'issued'
    STATUS_PARTIAL = 'partial'
    STATUS_PAID = 'paid'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_ISSUED, 'Issued'),
        (STATUS_PARTIAL, 'Partially Paid'),
        (STATUS_PAID, 'Paid'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField(blank=True)
    customer_phone = models.CharField(max_length=20, blank=True)
    invoice_number = models.CharField(max_length=100, unique=True)
    issue_date = models.DateField()
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    description = models.TextField(blank=True)
    
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, null=True, blank=True)
    category = models.ForeignKey('categories.Category', on_delete=models.SET_NULL, null=True, blank=True)
    
    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        ordering = ['due_date', '-issue_date']

    def __str__(self):
        return f"{self.invoice_number} ({self.customer_name}) — {self.amount:,.2f}"

    @property
    def balance(self):
        return self.amount - self.amount_paid

    @property
    def is_overdue(self):
        from django.utils import timezone
        return self.status in ['issued', 'partial'] and self.due_date < timezone.now().date()

    def get_status_color(self):
        colors = {'draft': 'secondary', 'issued': 'primary', 'partial': 'warning', 'paid': 'success', 'cancelled': 'dark'}
        return colors.get(self.status, 'secondary')


class ReceivablePayment(TimeStampedModel):
    receivable = models.ForeignKey(Receivable, on_delete=models.CASCADE, related_name='payment_records')
    transaction = models.OneToOneField('transactions.Transaction', on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    reference = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Payment of {self.amount:,.2f} for {self.receivable.invoice_number}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            self.receivable.amount_paid += self.amount
            if self.receivable.amount_paid >= self.receivable.amount:
                self.receivable.status = Receivable.STATUS_PAID
            elif self.receivable.amount_paid > 0:
                self.receivable.status = Receivable.STATUS_PARTIAL
            self.receivable.save()
