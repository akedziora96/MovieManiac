import getpass

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email

from users.models import CustomUser


class Command(BaseCommand):
    help = "Create a regular user (non-staff, non-superuser)"
    requires_migrations_checks = True

    def add_arguments(self, parser):
        parser.add_argument("--email", help="User email")
        parser.add_argument("--password", help="User password")
        parser.add_argument("--first-name", default="", help="First name (optional)")
        parser.add_argument("--last-name", default="", help="Last name (optional)")
        parser.add_argument(
            "--noinput",
            "--no-input",
            action="store_false",
            dest="interactive",
            help="Do not prompt for input (requires --email and --password)",
        )

    def handle(self, *args, **options):
        email = options.get("email")
        password = options.get("password")
        first_name = options.get("first_name", "")
        last_name = options.get("last_name", "")
        interactive = options.get("interactive", True)

        if interactive:
            email = email or self._prompt_email()
            first_name = first_name or input("First name (optional): ").strip()
            last_name = last_name or input("Last name (optional): ").strip()
            password = password or self._prompt_password()
        else:
            if not email or not password:
                raise CommandError("--email and --password are required with --noinput")

        self._validate_email(email)

        if CustomUser.objects.filter(email=email).exists():
            raise CommandError(f"User with email '{email}' already exists")

        user = CustomUser.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )

        self._print_success(user, interactive)


    def _prompt_email(self):
        while True:
            email = input("Email address: ").strip()
            try:
                self._validate_email(email)
                return email
            except CommandError as e:
                self.stderr.write(str(e))

    def _prompt_password(self):
        while True:
            p1 = getpass.getpass("Password: ")
            p2 = getpass.getpass("Password (again): ")

            if not p1:
                self.stderr.write("Password cannot be empty.")
            elif p1 != p2:
                self.stderr.write("Passwords do not match.")
            else:
                return p1

    def _validate_email(self, email):
        try:
            validate_email(email)
        except ValidationError:
            raise CommandError(f"Invalid email address: {email}")

    def _print_success(self, user, interactive):
        if not interactive:
            self.stdout.write(f"User created: {user.email}")
            return

        self.stdout.write(self.style.SUCCESS("User created successfully"))
        self.stdout.write(f"   ID: {user.id}")
        self.stdout.write(f"   Email: {user.email}")
        if user.first_name or user.last_name:
            self.stdout.write(f"   Name: {user.get_full_name()}")
        self.stdout.write(f"   Active: {user.is_active}")
        self.stdout.write(f"   Staff: {user.is_staff}")