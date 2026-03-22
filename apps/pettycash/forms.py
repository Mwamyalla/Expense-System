from django import forms
from .models import PettyCashAccount, PettyCashRequest, PettyCashReplenishment


class PettyCashAccountForm(forms.ModelForm):
    class Meta:
        model = PettyCashAccount
        fields = ['name', 'custodian', 'max_limit', 'warning_threshold', 'company', 'branch', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'custodian': forms.Select(attrs={'class': 'form-select'}),
            'max_limit': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'warning_threshold': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
        }


class PettyCashRequestForm(forms.ModelForm):
    class Meta:
        model = PettyCashRequest
        fields = ['account', 'amount_requested', 'purpose', 'category']
        widgets = {
            'account': forms.Select(attrs={'class': 'form-select'}),
            'amount_requested': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'purpose': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }


class PettyCashRetireForm(forms.ModelForm):
    class Meta:
        model = PettyCashRequest
        fields = ['amount_retired']
        labels = {'amount_retired': 'Actual Amount Spent'}
        widgets = {
            'amount_retired': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }


class PettyCashReplenishmentForm(forms.ModelForm):
    funding_account = forms.ModelChoiceField(
        queryset=None,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Fund From Account'
    )

    class Meta:
        model = PettyCashReplenishment
        fields = ['date', 'amount', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from apps.accounts.models import Account
        self.fields['funding_account'].queryset = Account.objects.filter(is_active=True, is_deleted=False)
