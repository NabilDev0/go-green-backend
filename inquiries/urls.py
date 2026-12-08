from django.urls import path

from .views import (
    ContactCreateView,
    RegistrationCreateView,
)


urlpatterns = [
    path(
        "contact/",
        ContactCreateView.as_view(),
        name="contact-create",
    ),

    path(
        "registrations/",
        RegistrationCreateView.as_view(),
        name="registration-create",
    ),
]
