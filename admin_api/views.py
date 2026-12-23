from decimal import Decimal, InvalidOperation

from django.contrib.auth import authenticate
from django.db import transaction
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from content.models import Section, SiteSettings
from inquiries.models import ContactMessage, InquiryStatus, Registration
from programs.models import Program, TrainingField

from .authentication import BearerTokenAuthentication


class AdminAPIView(APIView):
    authentication_classes = [BearerTokenAuthentication]
    permission_classes = [IsAdminUser]


def iso(value):
    return value.isoformat() if value is not None and hasattr(value, "isoformat") else value


def image_url(request, image):
    if not image:
        return None
    try:
        return request.build_absolute_uri(image.url)
    except (ValueError, AttributeError):
        return None


def translated(obj, field):
    base = getattr(obj, field, "") or ""
    return {
        "ar": getattr(obj, f"{field}_ar", None) or base,
        "en": getattr(obj, f"{field}_en", None) or base,
    }


def set_translated(obj, field, data):
    # Set modeltranslation fields from *_ar/*_en request values
    ar_key = f"{field}_ar"
    en_key = f"{field}_en"

    if ar_key in data:
        setattr(obj, ar_key, data.get(ar_key) or "")
    if en_key in data:
        setattr(obj, en_key, data.get(en_key) or "")

    # Also accept a single base-language field when supplied.
    if field in data and ar_key not in data and en_key not in data:
        setattr(obj, field, data.get(field) or "")


def parse_decimal(value):
    if value in (None, ""):
        return None
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError("price must be a valid decimal number")


def section_data(request, section):
    title = translated(section, "title")
    body = translated(section, "body")
    return {
        "id": section.id,
        "key": section.key,
        "title_ar": title["ar"],
        "title_en": title["en"],
        "body_ar": body["ar"],
        "body_en": body["en"],
        "image": image_url(request, section.image),
        "is_published": section.is_published,
    }


def field_data(request, field):
    title = translated(field, "title")
    summary = translated(field, "summary")
    return {
        "id": field.id,
        "slug": field.slug,
        "title_ar": title["ar"],
        "title_en": title["en"],
        "summary_ar": summary["ar"],
        "summary_en": summary["en"],
        "order": field.order,
        "is_published": field.is_published,
        "image": image_url(request, field.image),
    }


def program_data(request, program):
    title = translated(program, "title")
    description = translated(program, "description")
    trainer = translated(program, "trainer")
    duration = translated(program, "duration")
    location = translated(program, "location")
    return {
        "id": program.id,
        "field_id": program.field_id,
        "field_slug": program.field.slug,
        "title_ar": title["ar"],
        "title_en": title["en"],
        "description_ar": description["ar"],
        "description_en": description["en"],
        "trainer_ar": trainer["ar"],
        "trainer_en": trainer["en"],
        "start_date": iso(program.start_date),
        "duration_ar": duration["ar"],
        "duration_en": duration["en"],
        "mode": program.mode,
        "location_ar": location["ar"],
        "location_en": location["en"],
        "price": str(program.price) if program.price is not None else "",
        "registration_open": program.registration_open,
        "is_published": program.is_published,
        "image": image_url(request, program.image),
    }


def contact_data(contact):
    return {
        "id": contact.id,
        "name": contact.name,
        "email": contact.email,
        "phone": contact.phone,
        "message": contact.message,
        "status": contact.status,
        "internal_notes": contact.internal_notes,
        "created_at": iso(contact.created_at),
    }


def registration_data(registration):
    title = translated(registration.program, "title")
    return {
        "id": registration.id,
        "program": registration.program_id,
        "program_title_ar": title["ar"],
        "program_title_en": title["en"],
        "name": registration.name,
        "email": registration.email,
        "phone": registration.phone,
        "notes": registration.notes,
        "status": registration.status,
        "internal_notes": registration.internal_notes,
        "created_at": iso(registration.created_at),
    }


class AdminLoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"detail": "Username and password are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = authenticate(
            request=request, username=username, password=password)
        if user is None or not user.is_active or not user.is_staff:
            return Response(
                {"detail": "Invalid username or password."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        Token.objects.filter(user=user).delete()
        token = Token.objects.create(user=user)
        return Response({
            "token": token.key,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_staff": user.is_staff,
                "is_superuser": user.is_superuser,
            },
        })


class AdminLogoutView(AdminAPIView):
    def post(self, request):
        if request.auth:
            request.auth.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminBootstrapView(AdminAPIView):
    def get(self, request):
        settings_obj = SiteSettings.get_solo()
        address = translated(settings_obj, "address")
        footer = translated(settings_obj, "footer_text")

        contacts = list(ContactMessage.objects.all().order_by("-created_at"))
        registrations = list(
            Registration.objects.select_related(
                "program").all().order_by("-created_at")
        )
        fields = list(TrainingField.objects.all())
        programs = list(Program.objects.select_related("field").all())
        sections = list(Section.objects.all())

        return Response({
            "overview": {
                "username": request.user.username,
                "counts": {
                    "fields": len(fields),
                    "programs": len(programs),
                    "openPrograms": sum(
                        p.is_published and p.registration_open for p in programs
                    ),
                    "contacts": len(contacts),
                    "newContacts": sum(
                        c.status == InquiryStatus.NEW for c in contacts
                    ),
                    "registrations": len(registrations),
                    "newRegistrations": sum(
                        r.status == InquiryStatus.NEW for r in registrations
                    ),
                },
            },
            "contacts": [contact_data(item) for item in contacts],
            "registrations": [registration_data(item) for item in registrations],
            "fields": [field_data(request, item) for item in fields],
            "programs": [program_data(request, item) for item in programs],
            "settings": {
                "whatsapp": settings_obj.whatsapp or "",
                "email": settings_obj.email or "",
                "address_ar": address["ar"],
                "address_en": address["en"],
                "footer_text_ar": footer["ar"],
                "footer_text_en": footer["en"],
                "linkedin": settings_obj.linkedin or "",
                "instagram": settings_obj.instagram or "",
                "facebook": settings_obj.facebook or "",
                "logo": image_url(request, settings_obj.logo),
            },
            "sections": [section_data(request, item) for item in sections],
        })


class AdminInboxItemView(AdminAPIView):
    def get_object(self, item_type, item_id):
        normalized = item_type.rstrip("s").lower()
        if normalized in {"contact", "message"}:
            return ContactMessage.objects.get(pk=item_id), "contact"
        if normalized == "registration":
            return Registration.objects.get(pk=item_id), "registration"
        return None, None

    def patch(self, request, item_type, item_id):
        try:
            item, normalized = self.get_object(item_type, item_id)
        except (ContactMessage.DoesNotExist, Registration.DoesNotExist):
            return Response({"detail": "Inbox item not found."}, status=404)

        if item is None:
            return Response({"detail": "Invalid inbox item type."}, status=400)

        if "status" in request.data:
            allowed = {choice[0] for choice in InquiryStatus.choices}
            if request.data["status"] not in allowed:
                return Response({"detail": "Invalid status."}, status=400)
            item.status = request.data["status"]

        if "internal_notes" in request.data:
            item.internal_notes = request.data["internal_notes"] or ""

        item.save(update_fields=["status", "internal_notes"])
        return Response(
            contact_data(
                item) if normalized == "contact" else registration_data(item)
        )

    def delete(self, request, item_type, item_id):
        try:
            item, _ = self.get_object(item_type, item_id)
        except (ContactMessage.DoesNotExist, Registration.DoesNotExist):
            return Response({"detail": "Inbox item not found."}, status=404)

        if item is None:
            return Response({"detail": "Invalid inbox item type."}, status=400)

        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminFieldCreateView(AdminAPIView):
    def post(self, request):
        data = request.data
        required = ["slug"]
        missing = [key for key in required if not data.get(key)]
        if missing:
            return Response({"detail": f"Missing fields: {', '.join(missing)}"}, status=400)

        field = TrainingField(slug=data["slug"])
        set_translated(field, "title", data)
        set_translated(field, "summary", data)
        field.order = data.get("order", 0)
        field.is_published = data.get("is_published", True)
        if request.FILES.get("image"):
            field.image = request.FILES["image"]
        field.save()
        return Response(field_data(request, field), status=status.HTTP_201_CREATED)


class AdminFieldDetailView(AdminAPIView):
    def patch(self, request, pk):
        try:
            field = TrainingField.objects.get(pk=pk)
        except TrainingField.DoesNotExist:
            return Response({"detail": "Training field not found."}, status=404)

        data = request.data
        if "slug" in data:
            field.slug = data["slug"]
        set_translated(field, "title", data)
        set_translated(field, "summary", data)
        if "order" in data:
            field.order = data["order"]
        if "is_published" in data:
            field.is_published = data["is_published"]
        if request.FILES.get("image"):
            field.image = request.FILES["image"]
        field.save()
        return Response(field_data(request, field))

    def delete(self, request, pk):
        try:
            field = TrainingField.objects.get(pk=pk)
            field.delete()
        except TrainingField.DoesNotExist:
            return Response({"detail": "Training field not found."}, status=404)
        except Exception:
            return Response(
                {"detail": "This field cannot be deleted while programs use it."},
                status=409,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminProgramCreateView(AdminAPIView):
    def post(self, request):
        data = request.data
        try:
            field = TrainingField.objects.get(pk=data["field_id"])
        except (KeyError, TrainingField.DoesNotExist):
            return Response({"detail": "A valid field_id is required."}, status=400)

        program = Program(field=field)
        try:
            self.apply_program_data(program, data, request)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)
        program.save()
        return Response(program_data(request, program), status=status.HTTP_201_CREATED)

    @staticmethod
    def apply_program_data(program, data, request):
        set_translated(program, "title", data)
        set_translated(program, "description", data)
        set_translated(program, "trainer", data)
        set_translated(program, "duration", data)
        set_translated(program, "location", data)

        for field in ["start_date", "mode", "registration_open", "is_published"]:
            if field in data:
                setattr(program, field, data[field])

        if "price" in data:
            try:
                program.price = parse_decimal(data["price"])
            except ValueError as exc:
                raise ValueError(str(exc))

        if request.FILES.get("image"):
            program.image = request.FILES["image"]


class AdminProgramDetailView(AdminAPIView):
    def patch(self, request, pk):
        try:
            program = Program.objects.select_related("field").get(pk=pk)
        except Program.DoesNotExist:
            return Response({"detail": "Program not found."}, status=404)

        if "field_id" in request.data:
            try:
                program.field = TrainingField.objects.get(
                    pk=request.data["field_id"])
            except TrainingField.DoesNotExist:
                return Response({"detail": "Invalid field_id."}, status=400)

        try:
            AdminProgramCreateView.apply_program_data(
                program, request.data, request)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=400)

        program.save()
        return Response(program_data(request, program))

    def delete(self, request, pk):
        try:
            Program.objects.get(pk=pk).delete()
        except Program.DoesNotExist:
            return Response({"detail": "Program not found."}, status=404)
        return Response(status=status.HTTP_204_NO_CONTENT)


class AdminSiteSettingsView(AdminAPIView):
    def put(self, request):
        settings_obj = SiteSettings.get_solo()
        data = request.data

        for field in ["whatsapp", "linkedin", "instagram", "facebook", "email"]:
            if field in data:
                setattr(settings_obj, field, data[field] or "")

        set_translated(settings_obj, "address", data)
        set_translated(settings_obj, "footer_text", data)

        if request.FILES.get("logo"):
            settings_obj.logo = request.FILES["logo"]

        settings_obj.save()
        address = translated(settings_obj, "address")
        footer = translated(settings_obj, "footer_text")
        return Response({
            "whatsapp": settings_obj.whatsapp or "",
            "email": settings_obj.email or "",
            "address_ar": address["ar"],
            "address_en": address["en"],
            "footer_text_ar": footer["ar"],
            "footer_text_en": footer["en"],
            "linkedin": settings_obj.linkedin or "",
            "instagram": settings_obj.instagram or "",
            "facebook": settings_obj.facebook or "",
            "logo": image_url(request, settings_obj.logo),
        })


class AdminSectionView(AdminAPIView):
    def put(self, request, key):
        try:
            section = Section.objects.get(key=key)
        except Section.DoesNotExist:
            return Response({"detail": "Section not found."}, status=404)

        set_translated(section, "title", request.data)
        set_translated(section, "body", request.data)
        if "is_published" in request.data:
            section.is_published = request.data["is_published"]
        if request.FILES.get("image"):
            section.image = request.FILES["image"]
        section.save()
        return Response(section_data(request, section))
