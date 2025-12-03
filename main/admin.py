from django.contrib import admin
from .models import OrganisationInfo, Service


@admin.register(OrganisationInfo)
class OrganisationInfoAdmin(admin.ModelAdmin):
    list_display = ("name", "founded_year")
    search_fields = ("name", "tagline")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "display_order")
    list_editable = ("is_active", "display_order")
    search_fields = ("title",)
    list_filter = ("is_active",)
