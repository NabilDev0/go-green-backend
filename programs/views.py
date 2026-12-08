from django.utils import timezone

from rest_framework import generics

from .models import Program, TrainingField
from .serializers import (
    ProgramSerializer,
    TrainingFieldSerializer,
)


class FieldListView(generics.ListAPIView):

    serializer_class = TrainingFieldSerializer

    def get_queryset(self):
        return TrainingField.objects.filter(
            is_published=True,
        ).order_by(
            "order",
            "id",
        )


class FieldDetailView(generics.RetrieveAPIView):

    serializer_class = TrainingFieldSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return TrainingField.objects.filter(
            is_published=True,
        )


class ProgramListView(generics.ListAPIView):

    serializer_class = ProgramSerializer

    def get_queryset(self):
        queryset = Program.objects.filter(
            is_published=True,
        ).select_related(
            "field",
        )

        field_slug = self.request.query_params.get(
            "field",
        )

        upcoming = self.request.query_params.get(
            "upcoming",
        )

        if field_slug:
            queryset = queryset.filter(
                field__slug=field_slug,
            )

        if upcoming and upcoming.lower() == "true":
            queryset = queryset.filter(
                start_date__gte=timezone.localdate(),
            )

        return queryset.order_by(
            "-start_date",
            "-created_at",
        )


class ProgramDetailView(generics.RetrieveAPIView):

    serializer_class = ProgramSerializer

    def get_queryset(self):
        return Program.objects.filter(
            is_published=True,
        ).select_related(
            "field",
        )
