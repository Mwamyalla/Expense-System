from django.contrib.auth.models import AbstractUser
from django.db import models


class Role(models.Model):
    PERSONAL = 'personal'
    STAFF = 'staff'
    ACCOUNTANT = 'accountant'
    MANAGER = 'manager'
    AUDITOR = 'auditor'
    ADMIN = 'admin'

    ROLE_CHOICES = [
        (PERSONAL, 'Personal User'),
        (STAFF, 'Staff / Requester'),
        (ACCOUNTANT, 'Accountant / Finance Officer'),
        (MANAGER, 'Finance Manager'),
        (AUDITOR, 'Auditor'),
        (ADMIN, 'System Admin'),
    ]

    name = models.CharField(max_length=50, choices=ROLE_CHOICES, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.get_name_display()


class CustomUser(AbstractUser):
    ROLE_PERSONAL = 'personal'
    ROLE_STAFF = 'staff'
    ROLE_ACCOUNTANT = 'accountant'
    ROLE_MANAGER = 'manager'
    ROLE_AUDITOR = 'auditor'
    ROLE_ADMIN = 'admin'

    ROLE_CHOICES = [
        (ROLE_PERSONAL, 'Personal User'),
        (ROLE_STAFF, 'Staff / Requester'),
        (ROLE_ACCOUNTANT, 'Accountant / Finance Officer'),
        (ROLE_MANAGER, 'Finance Manager'),
        (ROLE_AUDITOR, 'Auditor'),
        (ROLE_ADMIN, 'System Admin'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_PERSONAL)
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    company = models.ForeignKey(
        'companies.Company',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='users'
    )
    branch = models.ForeignKey(
        'companies.Branch',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='users'
    )
    bio = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_personal(self):
        return self.role == self.ROLE_PERSONAL

    @property
    def is_staff_requester(self):
        return self.role == self.ROLE_STAFF

    @property
    def is_accountant(self):
        return self.role == self.ROLE_ACCOUNTANT

    @property
    def is_manager(self):
        return self.role == self.ROLE_MANAGER

    @property
    def is_auditor(self):
        return self.role == self.ROLE_AUDITOR

    @property
    def is_system_admin(self):
        return self.role == self.ROLE_ADMIN

    @property
    def can_approve(self):
        return self.role in [self.ROLE_MANAGER, self.ROLE_ADMIN]

    @property
    def can_view_reports(self):
        return self.role in [self.ROLE_ACCOUNTANT, self.ROLE_MANAGER, self.ROLE_AUDITOR, self.ROLE_ADMIN]

    @property
    def dashboard_url(self):
        return '/dashboard/'

    def get_avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return '/static/images/default-avatar.png'
