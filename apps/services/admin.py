from django.contrib import admin
from .models import (Service, SubService, ProcessStep, Benefit,
                     Environment, FAQ, ChecklistItem)

class ChecklistInline(admin.TabularInline):
    model = ChecklistItem
    extra = 1


class BenefitInline(admin.TabularInline):
    model = Benefit
    extra = 0

class SubServiceInline(admin.StackedInline):
    model = SubService
    extra = 0

class ProcessStepInline(admin.TabularInline):
    model = ProcessStep
    extra = 0

class EnvironmentInline(admin.StackedInline):
    model = Environment
    extra = 0

class FAQInline(admin.TabularInline):
    model = FAQ
    extra = 0


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "show_on_home", "is_active")
    list_editable = ("order", "show_on_home", "is_active")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ChecklistInline, BenefitInline, SubServiceInline, ProcessStepInline, EnvironmentInline, FAQInline]