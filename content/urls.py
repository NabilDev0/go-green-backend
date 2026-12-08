from django.urls import path

from .views import (
    PublishedListView,
    SiteView,
)


urlpatterns = [
    path(
        "site/",
        SiteView.as_view(),
        name="site",
    ),

    path(
        "objectives/",
        PublishedListView.as_view(),
        {
            "kind": "objective",
        },
        name="objectives",
    ),

    path(
        "values/",
        PublishedListView.as_view(),
        {
            "kind": "value",
        },
        name="values",
    ),

    path(
        "principles/",
        PublishedListView.as_view(),
        {
            "kind": "principle",
        },
        name="principles",
    ),
]
