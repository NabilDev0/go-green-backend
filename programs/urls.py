from django.urls import path

from .views import (
    FieldDetailView,
    FieldListView,
    ProgramDetailView,
    ProgramListView,
)


urlpatterns = [
    path(
        "fields/",
        FieldListView.as_view(),
        name="field-list",
    ),

    path(
        "fields/<slug:slug>/",
        FieldDetailView.as_view(),
        name="field-detail",
    ),

    path(
        "programs/",
        ProgramListView.as_view(),
        name="program-list",
    ),

    path(
        "programs/<int:pk>/",
        ProgramDetailView.as_view(),
        name="program-detail",
    ),
]
