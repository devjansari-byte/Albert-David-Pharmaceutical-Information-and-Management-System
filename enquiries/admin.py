from django.contrib import admin

from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "enquiry_type", "product", "status", "created_at")
    list_filter = ("enquiry_type", "status", "created_at")
    search_fields = ("full_name", "email", "organization", "message")
