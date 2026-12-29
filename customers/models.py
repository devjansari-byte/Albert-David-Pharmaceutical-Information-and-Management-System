from django.conf import settings
from django.db import models


class CustomerProfile(models.Model):
    """Extended customer/healthcare buyer profile linked to Django auth User."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="customer_profile",
    )
    organization_name = models.CharField(max_length=160, blank=True)
    phone = models.CharField(max_length=24)
    city = models.CharField(max_length=80, blank=True)
    address = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["user__username"]

    def __str__(self) -> str:
        return f"{self.user.get_full_name() or self.user.username}"
