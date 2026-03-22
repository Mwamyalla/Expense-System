from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import TimeStampedModel

User = get_user_model()


class ApprovalRequest(TimeStampedModel):
    STATUS_DRAFT = 'draft'
    STATUS_SUBMITTED = 'submitted'
    STATUS_UNDER_REVIEW = 'under_review'
    STATUS_VERIFIED = 'verified'
    STATUS_APPROVED = 'approved'
    STATUS_REJECTED = 'rejected'
    STATUS_PAID = 'paid'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_SUBMITTED, 'Submitted'),
        (STATUS_UNDER_REVIEW, 'Under Review'),
        (STATUS_VERIFIED, 'Verified'),
        (STATUS_APPROVED, 'Approved'),
        (STATUS_REJECTED, 'Rejected'),
        (STATUS_PAID, 'Paid'),
    ]

    transaction = models.OneToOneField('transactions.Transaction', on_delete=models.CASCADE, related_name='approval_request')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submitted_approvals')
    submitted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Approval Request for {self.transaction.reference} ({self.get_status_display()})"

    def get_status_color(self):
        colors = {
            'draft': 'secondary', 'submitted': 'info', 'under_review': 'warning', 'verified': 'primary',
            'approved': 'success', 'rejected': 'danger', 'paid': 'dark',
        }
        return colors.get(self.status, 'secondary')


class ApprovalStep(TimeStampedModel):
    ACTION_SUBMIT = 'submit'
    ACTION_VERIFY = 'verify'
    ACTION_APPROVE = 'approve'
    ACTION_REJECT = 'reject'
    ACTION_RETURN = 'return'

    ACTION_CHOICES = [
        (ACTION_SUBMIT, 'Submitted'),
        (ACTION_VERIFY, 'Verified'),
        (ACTION_APPROVE, 'Approved'),
        (ACTION_REJECT, 'Rejected'),
        (ACTION_RETURN, 'Returned for Correction'),
    ]

    request = models.ForeignKey(ApprovalRequest, on_delete=models.CASCADE, related_name='steps')
    actor = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    comment = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.actor.username} {self.get_action_display()} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
