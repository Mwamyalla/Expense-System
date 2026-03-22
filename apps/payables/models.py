from django.db import models
from apps.core.models import TimeStampedModel, ActiveManager


class Payable(TimeStampedModel):
    STATUS_DRAFT = 'draft'
    STATUS_ENTERED = 'entered'
    STATUS_PARTIAL = 'partial'
    STATUS_PAID = 'paid'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_ENTERED, 'Entered / Received'),
        (STATUS_PARTIAL, 'Partially Paid'),
        (STATUS_PAID, 'Paid'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    vendor_name = models.CharField(max_length=200)
    vendor_email = models.EmailField(blank=True)
    vendor_phone = models.CharField(max_length=20, blank=True)
    bill_number = models.CharField(max_length=100)
    bill_date = models.DateField()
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
        ordering = ['due_date', '-bill_date']

    def __str__(self):
        return f"{self.bill_number} ({self.vendor_name}) — {self.amount:,.2f}"

    @property
    def balance(self):
        return self.amount - self.amount_paid

    @property
    def is_overdue(self):
        from django.utils import timezone
        return self.status in ['entered', 'partial'] and self.due_date < timezone.now().date()

    def get_status_color(self):
        colors = {'draft': 'secondary', 'entered': 'primary', 'partial': 'warning', 'paid': 'success', 'cancelled': 'dark'}
        return colors.get(self.status, 'secondary')


class PayablePayment(TimeStampedModel):
    payable = models.ForeignKey(Payable, on_delete=models.CASCADE, related_name='payment_records')
    transaction = models.OneToOneField('transactions.Transaction', on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    reference = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Payment of {self.amount:,.2f} for {self.payable.bill_number}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            self.payable.amount_paid += self.amount
            if self.payable.amount_paid >= self.payable.amount:
                self.payable.status = Payable.STATUS_PAID
            elif self.payable.amount_paid > 0:
                self.payable.status = Payable.STATUS_PARTIAL
            self.payable.save()
