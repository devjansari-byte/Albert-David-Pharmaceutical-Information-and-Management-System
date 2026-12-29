from django.contrib import admin

from .models import ServiceOffering


@admin.register(ServiceOffering)
class ServiceOfferingAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "display_order", "is_featured", "is_active")
    list_filter = ("category", "is_featured", "is_active")
    search_fields = ("title", "summary")
    prepopulated_fields = {"slug": ("title",)}
