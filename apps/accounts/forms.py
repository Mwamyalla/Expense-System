from django import forms
from .models import Account


class AccountForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ['name', 'account_type', 'account_number', 'bank_name', 'currency', 'opening_balance', 'description', 'company', 'branch', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'account_type': forms.Select(attrs={'class': 'form-select'}),
            'account_number': forms.TextInput(attrs={'class': 'form-control'}),
            'bank_name': forms.TextInput(attrs={'class': 'form-control'}),
            'currency': forms.TextInput(attrs={'class': 'form-control'}),
            'opening_balance': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
        }


class TransferForm(forms.Form):
    from_account = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True, is_deleted=False),
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    to_account = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True, is_deleted=False),
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    amount = forms.DecimalField(max_digits=15, decimal_places=2, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}))
    description = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))

    def clean(self):
        cleaned_data = super().clean()
        from_acc = cleaned_data.get('from_account')
        to_acc = cleaned_data.get('to_account')
        if from_acc and to_acc and from_acc == to_acc:
            raise forms.ValidationError('Transfer accounts must be different.')
        return cleaned_data
