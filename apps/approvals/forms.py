from django import forms
from .models import ApprovalStep


class ApprovalActionForm(forms.ModelForm):
    class Meta:
        model = ApprovalStep
        fields = ['action', 'comment']
        widgets = {
            'action': forms.Select(attrs={'class': 'form-select'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional comment for this action...'}),
        }

    def __init__(self, *args, user=None, current_status=None, **kwargs):
        super().__init__(*args, **kwargs)
        if current_status == 'submitted' and user and user.role in ['accountant', 'manager', 'admin']:
            self.fields['action'].choices = [
                ('verify', 'Verify Request'),
                ('reject', 'Reject Request'),
                ('return', 'Return for Correction')
            ]
        elif current_status == 'verified' and user and user.can_approve:
            self.fields['action'].choices = [
                ('approve', 'Approve Request'),
                ('reject', 'Reject Request'),
                ('return', 'Return for Correction')
            ]
        else:
            self.fields['action'].choices = []
