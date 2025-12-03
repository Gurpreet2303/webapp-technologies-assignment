from django.contrib import admin
from .models import OrganisationInfo, Service, NewsItem, ContactMessage


@admin.register(OrganisationInfo)
class OrganisationInfoAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "contact_email", "founded_year")
    search_fields = ("name", "tagline", "location", "contact_email")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "icon_name", "is_active", "display_order")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("icon_name", "is_active", "display_order")
    search_fields = ("title", "short_description", "icon_name")
    list_filter = ("is_active",)
    ordering = ("display_order", "title")


@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "published_date", "is_published", "related_service")
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ("is_published", "published_date", "related_service")
    search_fields = ("title", "summary")
    date_hierarchy = "published_date"
    ordering = ("-published_date",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at")
    search_fields = ("subject", "name", "email", "message")
    date_hierarchy = "created_at"
