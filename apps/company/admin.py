from django.contrib import admin

from .models import AboutItem, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AboutItem)
class AboutItemAdmin(admin.ModelAdmin):
    list_display = ("title", "kind", "icon", "order")
    list_editable = ("order",)
    list_filter = ("kind",)
