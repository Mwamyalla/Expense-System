from django.db import models


class Asset(models.Model):
    name = models.CharField(max_length=150)
    acquisition_date = models.DateField()
    acquisition_cost = models.DecimalField(max_digits=14, decimal_places=2)
    current_value = models.DecimalField(max_digits=14, decimal_places=2)
    notes = models.TextField(blank=True)
