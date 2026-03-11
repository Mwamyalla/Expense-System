from django.db import models

from apps.companies.models import Branch


class Account(models.Model):
    class AccountType(models.TextChoices):
        CASH = "cash", "Cash"
        BANK = "bank", "Bank"
        MOBILE_MONEY = "mobile_money", "Mobile Money"
        PETTY_CASH = "petty_cash", "Petty Cash"
        CREDIT = "credit", "Credit"
        DIGITAL_WALLET = "digital_wallet", "Digital Wallet"

    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name="accounts")
    name = models.CharField(max_length=120)
    account_type = models.CharField(max_length=30, choices=AccountType.choices)
    opening_balance = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.get_account_type_display()})"
