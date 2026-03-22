from django.db import models
from apps.core.models import TimeStampedModel, ActiveManager


class Category(TimeStampedModel):
    INCOME = 'income'
    EXPENSE = 'expense'
    ASSET = 'asset'
    LIABILITY = 'liability'

    CATEGORY_TYPES = [
        (INCOME, 'Income'),
        (EXPENSE, 'Expense'),
        (ASSET, 'Asset'),
        (LIABILITY, 'Liability'),
    ]

    name = models.CharField(max_length=200)
    category_type = models.CharField(max_length=20, choices=CATEGORY_TYPES, default=EXPENSE)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children')
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, default='#6366f1', help_text='Hex color code')
    icon = models.CharField(max_length=50, default='bi-tag', help_text='Bootstrap icon class')
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, null=True, blank=True, related_name='categories')
    is_active = models.BooleanField(default=True)

    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['category_type', 'name']

    def __str__(self):
        if self.parent:
            return f"{self.parent.name} → {self.name}"
        return self.name

    @property
    def is_parent(self):
        return self.parent is None

    @property
    def full_name(self):
        if self.parent:
            return f"{self.parent.name} / {self.name}"
        return self.name
