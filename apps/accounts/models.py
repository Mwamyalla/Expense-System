from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import TimeStampedModel, ActiveManager

User = get_user_model()


class Account(TimeStampedModel):
    CASH = 'cash'
    BANK = 'bank'
    MOBILE_MONEY = 'mobile_money'
    PETTY_CASH = 'petty_cash'
    CREDIT = 'credit'
    WALLET = 'wallet'

    ACCOUNT_TYPES = [
        (CASH, 'Cash'),
        (BANK, 'Bank Account'),
        (MOBILE_MONEY, 'Mobile Money'),
        (PETTY_CASH, 'Petty Cash'),
        (CREDIT, 'Credit Account'),
        (WALLET, 'Digital Wallet'),
    ]

    name = models.CharField(max_length=200)
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES, default=CASH)
    account_number = models.CharField(max_length=100, blank=True)
    bank_name = models.CharField(max_length=200, blank=True)
    currency = models.CharField(max_length=10, default='USD')
    opening_balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    current_balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    description = models.TextField(blank=True)
    company = models.ForeignKey('companies.Company', on_delete=models.CASCADE, related_name='accounts', null=True, blank=True)
    branch = models.ForeignKey('companies.Branch', on_delete=models.SET_NULL, null=True, blank=True, related_name='accounts')
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='personal_accounts')
    is_active = models.BooleanField(default=True)

    objects = ActiveManager()
    all_objects = models.Manager()

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_account_type_display()}) — {self.currency} {self.current_balance:,.2f}"

    def get_type_icon(self):
        icons = {
            'cash': 'bi-cash-stack',
            'bank': 'bi-bank',
            'mobile_money': 'bi-phone',
            'petty_cash': 'bi-wallet2',
            'credit': 'bi-credit-card',
            'wallet': 'bi-wallet',
        }
        return icons.get(self.account_type, 'bi-piggy-bank')

    def get_type_color(self):
        colors = {
            'cash': 'success',
            'bank': 'primary',
            'mobile_money': 'warning',
            'petty_cash': 'info',
            'credit': 'danger',
            'wallet': 'purple',
        }
        return colors.get(self.account_type, 'secondary')
