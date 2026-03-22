from django import forms
from .models import Payable, PayablePayment


class PayableForm(forms.ModelForm):
    class Meta:
        model = Payable
        fields = [
            'vendor_name', 'vendor_email', 'vendor_phone', 'bill_number',
            'bill_date', 'due_date', 'amount', 'category', 'company', 'description'
        ]
        widgets = {
            'vendor_name': forms.TextInput(attrs={'class': 'form-control'}),
            'vendor_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'vendor_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'bill_number': forms.TextInput(attrs={'class': 'form-control'}),
            'bill_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class PayablePaymentForm(forms.ModelForm):
    account = forms.ModelChoiceField(
        queryset=None,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Pay from Account'
    )
    
    class Meta:
        model = PayablePayment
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
