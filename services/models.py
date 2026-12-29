from django.db import models
from django.utils.text import slugify


class ServiceOffering(models.Model):
    """Pharmaceutical manufacturing, regulatory, QA, or logistics service."""

    CATEGORY_MANUFACTURING = "manufacturing"
    CATEGORY_QUALITY = "quality"
    CATEGORY_REGULATORY = "regulatory"
    CATEGORY_LOGISTICS = "logistics"

    CATEGORY_CHOICES = [
        (CATEGORY_MANUFACTURING, "Contract Manufacturing"),
        (CATEGORY_QUALITY, "Quality Assurance & Testing"),
        (CATEGORY_REGULATORY, "Regulatory & Pharmacovigilance"),
        (CATEGORY_LOGISTICS, "Cold-Chain & Distribution"),
    ]

    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default=CATEGORY_MANUFACTURING)
    summary = models.CharField(max_length=280)
    details = models.TextField()
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["display_order", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "service"
            candidate = base_slug
            counter = 1
            while ServiceOffering.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                counter += 1
                candidate = f"{base_slug}-{counter}"
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title
