from django.contrib import admin
from solo.admin import SingletonModelAdmin

from .models import SiteSettings, Section, ListItem


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonModelAdmin):
    pass


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = (
        "key",
        "title",
        "is_published",
    )

    list_filter = (
        "key",
        "is_published",
    )

    search_fields = (
        "title",
        "body",
    )


@admin.register(ListItem)
class ListItemAdmin(admin.ModelAdmin):
    list_display = (
        "kind",
        "title",
        "order",
        "is_published",
    )

    list_filter = (
        "kind",
        "is_published",
    )

    search_fields = (
        "title",
        "text",
    )

    list_editable = (
        "order",
        "is_published",
    )
