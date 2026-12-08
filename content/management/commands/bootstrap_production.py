import os

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Load Go Green content and create the production admin user."

    def handle(self, *args, **options):
        self.stdout.write("Loading Go Green content...")
        call_command("seed_content")

        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")

        if not username or not email or not password:
            self.stdout.write(
                self.style.WARNING(
                    "Production admin variables are missing. "
                    "Content was loaded, but no admin user was created."
                )
            )
            return

        User = get_user_model()

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "is_staff": True,
                "is_superuser": True,
            },
        )

        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()

        if created:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Production admin user '{username}' was created."
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Production admin user '{username}' was updated."
                )
            )
