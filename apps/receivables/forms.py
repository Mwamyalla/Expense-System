from django import forms
from .models import Receivable, ReceivablePayment


class ReceivableForm(forms.ModelForm):
    class Meta:
        model = Receivable
        fields = [
            'customer_name', 'customer_email', 'customer_phone', 'invoice_number',
            'issue_date', 'due_date', 'amount', 'category', 'company', 'description'
        ]
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'customer_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'customer_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'invoice_number': forms.TextInput(attrs={'class': 'form-control'}),
            'issue_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class ReceivablePaymentForm(forms.ModelForm):
    account = forms.ModelChoiceField(
        queryset=None,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Receive to Account'
    )
    
    class Meta:
        model = ReceivablePayment
        fields = ['date', 'amount', 'reference', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'reference': forms.TextInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

    def __init__(self, *args, user=None, max_amount=None, **kwargs):
        super().__init__(*args, **kwargs)
        from apps.accounts.models import Account
        if user and user.is_personal:
            self.fields['account'].queryset = Account.objects.filter(owner=user, is_active=True, is_deleted=False)
        else:
            qs = Account.objects.filter(is_active=True, is_deleted=False)
            if user and user.company:
                qs = qs.filter(company=user.company)
            self.fields['account'].queryset = qs
            
        if max_amount is not None:
            self.fields['amount'].widget.attrs['max'] = max_amount
            self.fields['amount'].initial = max_amount
