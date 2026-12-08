from rest_framework import serializers

from .models import (
    ListItem,
    Section,
    SiteSettings,
)


class SiteSettingsSerializer(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()

    class Meta:
        model = SiteSettings

        fields = (
            "whatsapp",
            "linkedin",
            "instagram",
            "facebook",
            "email",
            "address",
            "logo",
            "footer_text",
        )

    def get_logo(self, obj):
        if not obj.logo:
            return None

        request = self.context.get("request")

        if request:
            return request.build_absolute_uri(
                obj.logo.url
            )

        return obj.logo.url


class SectionSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = Section

        fields = (
            "key",
            "title",
            "body",
            "image",
        )

    def get_image(self, obj) -> str | None:
        if not obj.image:
            return None

        request = self.context.get("request")

        if request:
            return request.build_absolute_uri(
                obj.image.url
            )

        return obj.image.url


class ListItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListItem

        fields = (
            "id",
            "kind",
            "title",
            "text",
            "order",
        )
