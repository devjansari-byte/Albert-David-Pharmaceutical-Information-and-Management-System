from django.contrib import admin

from .models import PharmaceuticalProduct


@admin.register(PharmaceuticalProduct)
class PharmaceuticalProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku_code", "category", "dosage_form", "strength", "is_active", "created_at")
    list_filter = ("category", "is_active")
    search_fields = ("name", "generic_name", "sku_code")
    prepopulated_fields = {"slug": ("name",)}
