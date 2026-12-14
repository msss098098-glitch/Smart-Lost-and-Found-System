
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from accounts.models import UserProfile


class Command(BaseCommand):
    help = "Create or update administrator account"

    def handle(self, *args, **options):
        username = os.getenv("shouqlama22@gmail.com", "").strip().lower()
        email = os.getenv("shouqlama22@gmail.com", "").strip().lower()
        password = os.getenv("!@#$Password!@#$", "")

        if not username or not email or not password:
            raise CommandError(
                "ADMIN_USERNAME, ADMIN_EMAIL and ADMIN_PASSWORD must be configured."
            )

        if username != email:
            raise CommandError(
                "ADMIN_USERNAME must be the same as ADMIN_EMAIL "
                "because login uses the email as username."
            )

        User = get_user_model()

        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email},
        )

        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password(password)
        user.save()

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.role = "ADMIN"
        profile.save(update_fields=["role"])

        self.stdout.write(
            self.style.SUCCESS(
                f"Admin account {'created' if created else 'updated'} successfully."
            )
        )
