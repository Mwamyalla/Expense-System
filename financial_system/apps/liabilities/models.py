from django.db import models


class Liability(models.Model):
    name = models.CharField(max_length=150)
    start_date = models.DateField()
    principal_amount = models.DecimalField(max_digits=14, decimal_places=2)
    outstanding_balance = models.DecimalField(max_digits=14, decimal_places=2)
    notes = models.TextField(blank=True)
