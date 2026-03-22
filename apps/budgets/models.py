from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import TimeStampedModel, ActiveManager

User = get_user_model()


class Budget(TimeStampedModel):
    ANNUAL = 'annual'
    MONTHLY = 'monthly'
    QUARTERLY = 'quarterly'
    PROJECT = 'project'
    DEPARTMENT = 'department'

    BUDGET_TYPES = [
        (ANNUAL, 'Annual Budget'),
        (MONTHLY, 'Monthly Budget'),
        (QUARTERLY, 'Quarterly Budget'),
        (PROJECT, 'Project Budget'),
        (DEPARTMENT, 'Department Budget'),
    ]

    STATUS_DRAFT = 'draft'
    STATUS_ACTIVE = 'active'
    STATUS_CLOSED = 'closed'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_ACTIVE, 'Active'),
        (STATUS_CLOSED, 'Closed'),
    ]

    name = models.CharField(max_length=200)
    budget_type = models.CharField(max_length=20, choices=BUDGET_TYPES, default=MONTHLY)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, null=True, blank=True)
    branch = models.ForeignKey('companies.Branch', on_delete=models.SET_NULL, null=True, blank=True)
    department = models.ForeignKey('companies.Department', on_delete=models.SET_NULL, null=True, blank=True)
    project = models.ForeignKey('companies.Project', on_delete=models.SET_NULL, null=True, blank=True, related_name='allocated_budgets')
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='owned_budgets')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_budgets')

    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.name} ({self.start_date} – {self.end_date})"

    @property
    def total_spent(self):
        return sum(line.spent for line in self.lines.all())

    @property
    def remaining(self):
        return self.total_amount - self.total_spent

    @property
    def percent_used(self):
        if self.total_amount == 0:
            return 0
        return min(int((self.total_spent / self.total_amount) * 100), 100)

    def get_status_color(self):
        colors = {'draft': 'secondary', 'active': 'success', 'closed': 'dark'}
        return colors.get(self.status, 'secondary')


class BudgetLine(TimeStampedModel):
    budget = models.ForeignKey(Budget, on_delete=models.CASCADE, related_name='lines')
    category = models.ForeignKey('categories.Category', on_delete=models.CASCADE)
    allocated = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    spent = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.budget.name} / {self.category.name}: {self.allocated}"

    @property
    def remaining(self):
        return self.allocated - self.spent

    @property
    def percent_used(self):
        if self.allocated == 0:
            return 0
        return min(int((self.spent / self.allocated) * 100), 100)

    @property
    def is_over_budget(self):
        return self.spent > self.allocated

    def refresh_spent(self):
        from apps.transactions.models import Transaction
        from django.db.models import Sum
        total = Transaction.objects.filter(
            category=self.category,
            status='posted',
            transaction_type='expense',
            date__gte=self.budget.start_date,
            date__lte=self.budget.end_date,
            is_deleted=False,
        ).aggregate(total=Sum('amount'))['total'] or 0
        self.spent = total
        self.save(update_fields=['spent'])
