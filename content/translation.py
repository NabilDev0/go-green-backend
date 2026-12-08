from modeltranslation.translator import (
    TranslationOptions,
    translator,
)

from .models import (
    SiteSettings,
    Section,
    ListItem,
)


class SiteSettingsTranslationOptions(
    TranslationOptions,
):
    fields = (
        "address",
        "footer_text",
    )


class SectionTranslationOptions(
    TranslationOptions,
):
    fields = (
        "title",
        "body",
    )


class ListItemTranslationOptions(
    TranslationOptions,
):
    fields = (
        "title",
        "text",
    )


translator.register(
    SiteSettings,
    SiteSettingsTranslationOptions,
)

translator.register(
    Section,
    SectionTranslationOptions,
)

translator.register(
    ListItem,
    ListItemTranslationOptions,
)
