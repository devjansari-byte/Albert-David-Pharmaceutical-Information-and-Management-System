from django.contrib import admin

from .models import Distributor


@admin.register(Distributor)
class DistributorAdmin(admin.ModelAdmin):
    list_display = ("company_name", "contact_person", "region", "city", "license_number", "status", "created_at")
    list_filter = ("status", "region")
    search_fields = ("company_name", "contact_person", "license_number", "city")
