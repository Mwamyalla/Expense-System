from django import forms

from .models import Transaction


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = [
            "account",
            "category",
            "transaction_type",
            "amount",
            "transaction_date",
            "description",
            "status",
        ]
        widgets = {
            "transaction_date": forms.DateInput(attrs={"type": "date"}),
        }
