from django.contrib import admin

from .models import CustomerProfile


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "organization_name", "phone", "city", "is_verified", "updated_at")
    list_filter = ("is_verified", "city")
    search_fields = ("user__username", "user__email", "organization_name", "phone")
