from django.db import models

from apps.accounts.models import Account


class Reconciliation(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        COMPLETED = "completed", "Completed"

    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="reconciliations")
    statement_start = models.DateField()
    statement_end = models.DateField()
    book_balance = models.DecimalField(max_digits=14, decimal_places=2)
    statement_balance = models.DecimalField(max_digits=14, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
