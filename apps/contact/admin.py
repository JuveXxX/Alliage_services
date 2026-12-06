from django.contrib import admin
from .models import QuoteRequest, ContactMessage


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ("company", "contact_name", "phone", "delay", "status", "created_at")
    list_filter = ("status", "delay", "services")
    list_editable = ("status",)
    search_fields = ("company", "contact_name", "email", "phone")
    filter_horizontal = ("services",)
    date_hierarchy = "created_at"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read",)