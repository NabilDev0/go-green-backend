from rest_framework import generics
from rest_framework.throttling import AnonRateThrottle

from .models import ContactMessage, Registration
from .serializers import (
    ContactMessageSerializer,
    RegistrationSerializer,
)


class ContactCreateView(generics.CreateAPIView):

    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    throttle_classes = [
        AnonRateThrottle,
    ]


class RegistrationCreateView(generics.CreateAPIView):

    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer
    throttle_classes = [
        AnonRateThrottle,
    ]
