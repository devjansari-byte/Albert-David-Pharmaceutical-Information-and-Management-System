from django.db import models


class Distributor(models.Model):
    """Authorized pharmaceutical distributor or pending applicant."""

    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_SUSPENDED = "suspended"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending Review"),
        (STATUS_APPROVED, "Approved"),
        (STATUS_SUSPENDED, "Suspended"),
    ]

    company_name = models.CharField(max_length=160)
    contact_person = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=24)
    region = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    license_number = models.CharField(max_length=60, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["company_name"]

    def save(self, *args, **kwargs):
        self.license_number = self.license_number.strip().upper()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.company_name} ({self.region})"
