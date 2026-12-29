from django.db import models
from django.utils.text import slugify


class PharmaceuticalProduct(models.Model):
    """Pharmaceutical product managed inside AlbertDavidPIMS."""

    CATEGORY_TABLETS = "tablets"
    CATEGORY_CAPSULES = "capsules"
    CATEGORY_INJECTABLES = "injectables"
    CATEGORY_SYRUPS = "syrups"
    CATEGORY_TOPICALS = "topicals"

    CATEGORY_CHOICES = [
        (CATEGORY_TABLETS, "Tablets"),
        (CATEGORY_CAPSULES, "Capsules"),
        (CATEGORY_INJECTABLES, "Injectables"),
        (CATEGORY_SYRUPS, "Syrups & Suspensions"),
        (CATEGORY_TOPICALS, "Topicals"),
    ]

    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    generic_name = models.CharField(max_length=160, blank=True)
    sku_code = models.CharField(max_length=40, unique=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default=CATEGORY_TABLETS)
    dosage_form = models.CharField(max_length=80)
    strength = models.CharField(max_length=80)
    pack_size = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    product_image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        self.sku_code = self.sku_code.strip().upper()
        if not self.slug:
            base_slug = slugify(self.name) or "product"
            candidate = base_slug
            counter = 1
            while PharmaceuticalProduct.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                counter += 1
                candidate = f"{base_slug}-{counter}"
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.name} ({self.sku_code})"
