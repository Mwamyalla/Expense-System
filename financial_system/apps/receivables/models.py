from django.db import models


class Receivable(models.Model):
    customer_name = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    due_date = models.DateField()
    outstanding_balance = models.DecimalField(max_digits=14, decimal_places=2)
