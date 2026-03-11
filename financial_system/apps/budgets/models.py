from django.db import models

from apps.categories.models import Category
from apps.companies.models import Branch


class Budget(models.Model):
    name = models.CharField(max_length=120)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="budgets")
    period_start = models.DateField()
    period_end = models.DateField()
    approved = models.BooleanField(default=False)


class BudgetLine(models.Model):
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name="lines")
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
