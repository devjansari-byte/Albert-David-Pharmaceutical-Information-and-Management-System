from django.db import models


class Enquiry(models.Model):
    """Customer, healthcare partner, or distributor enquiry record."""

    TYPE_PRODUCT = "product"
    TYPE_SERVICE = "service"
    TYPE_DISTRIBUTION = "distribution"
    TYPE_QUALITY = "quality"

    TYPE_CHOICES = [
        (TYPE_PRODUCT, "Product Information"),
        (TYPE_SERVICE, "Service Inquiry"),
        (TYPE_DISTRIBUTION, "Distribution Partnership"),
        (TYPE_QUALITY, "Quality / Pharmacovigilance"),
    ]

    STATUS_NEW = "new"
    STATUS_IN_REVIEW = "in_review"
    STATUS_RESOLVED = "resolved"

    STATUS_CHOICES = [
        (STATUS_NEW, "New"),
        (STATUS_IN_REVIEW, "In Review"),
        (STATUS_RESOLVED, "Resolved"),
    ]

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=24)
    organization = models.CharField(max_length=160, blank=True)
    enquiry_type = models.CharField(max_length=32, choices=TYPE_CHOICES, default=TYPE_PRODUCT)
    product = models.ForeignKey(
        "products.PharmaceuticalProduct",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="enquiries",
    )
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Enquiries"

    def __str__(self) -> str:
        return f"{self.full_name} — {self.get_enquiry_type_display()}"
