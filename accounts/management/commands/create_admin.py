import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from accounts.models import UserProfile


class Command(BaseCommand):
    help = "Create or update administrator account"

    def handle(self, *args, **options):
        username = os.getenv("ADMIN_USERNAME")
        email = os.getenv("ADMIN_EMAIL")
        password = os.getenv("ADMIN_PASSWORD")

        if not all([username, email, password]):
            self.stdout.write("Admin credentials are not configured.")
            return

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

        UserProfile.objects.get_or_create(
            user=user,
            defaults={"role": "ADMIN"},
        )

        self.stdout.write(
            self.style.SUCCESS("Admin account is ready.")
        )