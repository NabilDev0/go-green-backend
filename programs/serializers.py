from rest_framework import serializers

from .models import (
    Program,
    TrainingField,
)


class TrainingFieldSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = TrainingField

        fields = (
            "id",
            "title",
            "slug",
            "summary",
            "image",
            "order",
        )

    def get_image(self, obj) -> str | None:
        if not obj.image:
            return None

        request = self.context.get("request")

        if request:
            return request.build_absolute_uri(
                obj.image.url
            ) if request else obj.image.url


class ProgramSerializer(serializers.ModelSerializer):
    field = serializers.SlugRelatedField(
        read_only=True,
        slug_field="slug",
    )

    image = serializers.SerializerMethodField()

    mode_label = serializers.CharField(
        source="get_mode_display",
        read_only=True,
    )

    class Meta:
        model = Program

        fields = (
            "id",
            "field",
            "title",
            "description",
            "trainer",
            "start_date",
            "duration",
            "mode",
            "mode_label",
            "location",
            "price",
            "image",
            "registration_open",
        )

    def get_image(self, obj) -> str | None:
        if not obj.image:
            return None

        request = self.context.get("request")

        if request:
            return request.build_absolute_uri(
                obj.image.url
            ) if request else obj.image.url
