from django.contrib import admin
from solo.admin import SingletonModelAdmin
from unfold.admin import ModelAdmin
from modeltranslation.admin import TabbedTranslationAdmin

from .models import SiteSettings, Section, ListItem


@admin.register(SiteSettings)
class SiteSettingsAdmin(
    ModelAdmin,
    SingletonModelAdmin,
    TabbedTranslationAdmin,
):
    fieldsets = (
        (
            "Contact",
            {
                "fields": (
                    "whatsapp",
                    "email",
                    "address",
                ),
            },
        ),
        (
            "Social links",
            {
                "fields": (
                    "linkedin",
                    "instagram",
                    "facebook",
                ),
            },
        ),
        (
            "Branding",
            {
                "fields": (
                    "logo",
                    "footer_text",
                ),
            },
        ),
    )


@admin.register(Section)
class SectionAdmin(ModelAdmin,
                   TabbedTranslationAdmin,
                   ):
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
class ListItemAdmin(ModelAdmin,
                    TabbedTranslationAdmin,):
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

    ordering = (
        "kind",
        "order",
    )
