from django.contrib import admin

from .models import TrainingField, Program


@admin.register(TrainingField)
class TrainingFieldAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "slug",
        "order",
        "is_published",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
        "summary",
    )

    list_editable = (
        "order",
        "is_published",
    )


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "field",
        "start_date",
        "mode",
        "registration_open",
        "is_published",
    )

    list_filter = (
        "field",
        "mode",
        "registration_open",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
        "trainer",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "field",
    )
