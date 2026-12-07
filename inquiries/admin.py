import csv

from django.contrib import admin
from django.http import HttpResponse
from unfold.admin import ModelAdmin

from .models import ContactMessage, Registration


@admin.action(
    description="Export selected records to CSV"
)
def export_csv(modeladmin, request, queryset):
    response = HttpResponse(
        content_type="text/csv",
    )

    response["Content-Disposition"] = (
        'attachment; filename="go-green-inquiries.csv"'
    )

    writer = csv.writer(response)

    fields = [
        field.name
        for field in queryset.model._meta.fields
    ]

    writer.writerow(fields)

    for obj in queryset:
        writer.writerow(
            [
                getattr(obj, field)
                for field in fields
            ]
        )

    return response


@admin.register(ContactMessage)
class ContactMessageAdmin(ModelAdmin):
    list_display = (
        "name",
        "email",
        "phone",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "message",
    )

    readonly_fields = (
        "created_at",
        "honeypot",
    )

    actions = (
        export_csv,
    )


@admin.register(Registration)
class RegistrationAdmin(ModelAdmin):
    list_display = (
        "name",
        "email",
        "phone",
        "program",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "program",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "program__title",
    )

    readonly_fields = (
        "created_at",
        "honeypot",
    )

    autocomplete_fields = (
        "program",
    )

    actions = (
        export_csv,
    )
