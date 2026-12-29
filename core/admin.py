from django.contrib import admin

from .models import CompanyActivity


@admin.register(CompanyActivity)
class CompanyActivityAdmin(admin.ModelAdmin):
    list_display = ("title", "activity_type", "event_date", "location", "is_published")
    list_filter = ("activity_type", "is_published", "event_date")
    search_fields = ("title", "summary", "location")
    prepopulated_fields = {"slug": ("title",)}
