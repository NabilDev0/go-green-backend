from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ListItem, Section, SiteSettings
from .serializers import (
    ListItemSerializer,
    SectionSerializer,
    SiteSettingsSerializer,
)


@method_decorator(cache_page(60), name="dispatch")
class SiteView(APIView):
    @extend_schema(responses=OpenApiTypes.OBJECT)
    def get(self, request):
        sections = Section.objects.filter(
            is_published=True
        )

        section_map = {
            section.key: SectionSerializer(
                section,
                context={"request": request},
            ).data
            for section in sections
        }

        return Response({
            "settings": SiteSettingsSerializer(
                SiteSettings.get_solo(),
                context={"request": request},
            ).data,
            "sections": section_map,
        })


class PublishedListView(generics.ListAPIView):
    serializer_class = ListItemSerializer
    queryset = ListItem.objects.none()

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return self.queryset

        return ListItem.objects.filter(
            kind=self.kwargs["kind"],
            is_published=True,
        )
