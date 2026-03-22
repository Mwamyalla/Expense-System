from django import forms
from .models import Budget, BudgetLine


class BudgetForm(forms.ModelForm):
    class Meta:
        model = Budget
        fields = ['name', 'budget_type', 'total_amount', 'start_date', 'end_date', 'company', 'branch', 'department', 'project', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'budget_type': forms.Select(attrs={'class': 'form-select'}),
            'total_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'project': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class BudgetLineForm(forms.ModelForm):
    class Meta:
        model = BudgetLine
        fields = ['category', 'allocated', 'notes']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'allocated': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.TextInput(attrs={'class': 'form-control'}),
        }
