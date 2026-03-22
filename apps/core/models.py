"""
Core app — abstract base models, utilities, mixins.
"""
from django.db import models
from django.contrib.auth import get_user_model


class TimeStampedModel(models.Model):
    """Abstract base model with timestamps and soft-delete support."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        abstract = True

    def soft_delete(self):
        self.is_deleted = True
        self.save()


class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)
