from django import forms
from .models import Transaction, TransactionAttachment


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = [
            'transaction_type', 'date', 'amount', 'account', 'category',
            'description', 'notes', 'company', 'branch', 'department', 'project'
        ]
        widgets = {
            'transaction_type': forms.Select(attrs={'class': 'form-select', 'id': 'id_transaction_type'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'account': forms.Select(attrs={'class': 'form-select', 'id': 'id_account'}),
            'category': forms.Select(attrs={'class': 'form-select', 'id': 'id_category'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Brief description'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Additional notes (optional)'}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'project': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, user=None, transaction_type=None, **kwargs):
        super().__init__(*args, **kwargs)
        if transaction_type:
            self.fields['transaction_type'].initial = transaction_type
        if user and user.is_personal:
            # Only show personal accounts
            from apps.accounts.models import Account
            self.fields['account'].queryset = Account.objects.filter(owner=user, is_active=True, is_deleted=False)
            del self.fields['company']
            del self.fields['branch']
            del self.fields['department']
            del self.fields['project']


class TransactionAttachmentForm(forms.ModelForm):
    class Meta:
        model = TransactionAttachment
        fields = ['file', 'description']
        widgets = {
            'file': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'File description'}),
        }


class TransactionFilterForm(forms.Form):
    search = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search...'}))
    transaction_type = forms.ChoiceField(
        required=False,
        choices=[('', 'All Types')] + Transaction.TRANSACTION_TYPES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'All Statuses')] + Transaction.STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date_from = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    date_to = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
