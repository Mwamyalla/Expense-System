from django.db import models


class ForecastSnapshot(models.Model):
    period = models.CharField(max_length=20)
    predicted_income = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    predicted_expense = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    generated_at = models.DateTimeField(auto_now_add=True)


class AnomalyAlert(models.Model):
    severity = models.CharField(max_length=20, default="medium")
    message = models.CharField(max_length=255)
    detected_at = models.DateTimeField(auto_now_add=True)
