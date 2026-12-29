from django.db import models
from django.utils.text import slugify


class CompanyActivity(models.Model):
    """Public company milestones, health outreach, and facility updates."""

    TYPE_HEALTHCARE = "healthcare"
    TYPE_QUALITY = "quality"
    TYPE_COMMUNITY = "community"
    TYPE_CORPORATE = "corporate"

    TYPE_CHOICES = [
        (TYPE_HEALTHCARE, "Healthcare Outreach"),
        (TYPE_QUALITY, "Quality & Manufacturing"),
        (TYPE_COMMUNITY, "Community & CSR"),
        (TYPE_CORPORATE, "Company Update"),
    ]

    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    activity_type = models.CharField(max_length=32, choices=TYPE_CHOICES, default=TYPE_HEALTHCARE)
    event_date = models.DateField()
    location = models.CharField(max_length=120, blank=True)
    summary = models.CharField(max_length=280)
    details = models.TextField()
    cover_image = models.ImageField(upload_to="activities/", blank=True, null=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-event_date", "title"]
        verbose_name_plural = "Company activities"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "activity"
            candidate = base_slug
            counter = 1
            while CompanyActivity.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                counter += 1
                candidate = f"{base_slug}-{counter}"
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title
