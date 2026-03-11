from django.db import models


class Payable(models.Model):
    vendor_name = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    due_date = models.DateField()
    outstanding_balance = models.DecimalField(max_digits=14, decimal_places=2)
