from rest_framework import serializers

from .models import (
    ContactMessage,
    Registration,
)


class ContactMessageSerializer(
    serializers.ModelSerializer
):
    honeypot = serializers.CharField(
        write_only=True,
        required=False,
        allow_blank=True,
    )

    class Meta:
        model = ContactMessage

        fields = (
            "name",
            "email",
            "phone",
            "message",
            "honeypot",
        )

    def validate_honeypot(self, value):
        if value:
            raise serializers.ValidationError(
                "Invalid submission."
            )

        return value


class RegistrationSerializer(
    serializers.ModelSerializer
):
    honeypot = serializers.CharField(
        write_only=True,
        required=False,
        allow_blank=True,
    )

    class Meta:
        model = Registration

        fields = (
            "program",
            "name",
            "email",
            "phone",
            "notes",
            "honeypot",
        )

    def validate_honeypot(self, value):
        if value:
            raise serializers.ValidationError(
                "Invalid submission."
            )

        return value

    def validate_program(self, value):
        if not value.is_published:
            raise serializers.ValidationError(
                "This program is not available."
            )

        if not value.registration_open:
            raise serializers.ValidationError(
                "Registration is closed for this program."
            )

        return value
