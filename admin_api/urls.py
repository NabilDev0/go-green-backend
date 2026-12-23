from django.urls import path

from .views import (
    AdminBootstrapView,
    AdminFieldCreateView,
    AdminFieldDetailView,
    AdminInboxItemView,
    AdminLoginView,
    AdminLogoutView,
    AdminProgramCreateView,
    AdminProgramDetailView,
    AdminSectionView,
    AdminSiteSettingsView,
)


urlpatterns = [
    path(
        "admin/auth/login/",
        AdminLoginView.as_view(),
        name="admin-login",
    ),
    path(
        "admin/auth/logout/",
        AdminLogoutView.as_view(),
        name="admin-logout",
    ),
    path(
        "admin/bootstrap/",
        AdminBootstrapView.as_view(),
        name="admin-bootstrap",
    ),
    path(
        "admin/inbox/<str:item_type>/<int:item_id>/",
        AdminInboxItemView.as_view(),
        name="admin-inbox-item",
    ),
    path(
        "admin/fields/",
        AdminFieldCreateView.as_view(),
        name="admin-field-create",
    ),
    path(
        "admin/fields/<int:pk>/",
        AdminFieldDetailView.as_view(),
        name="admin-field-detail",
    ),
    path(
        "admin/programs/",
        AdminProgramCreateView.as_view(),
        name="admin-program-create",
    ),
    path(
        "admin/programs/<int:pk>/",
        AdminProgramDetailView.as_view(),
        name="admin-program-detail",
    ),
    path(
        "admin/site-settings/",
        AdminSiteSettingsView.as_view(),
        name="admin-site-settings",
    ),
    path(
        "admin/sections/<slug:key>/",
        AdminSectionView.as_view(),
        name="admin-section",
    ),
]
