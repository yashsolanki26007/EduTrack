from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction
from getpass import getpass

from students.models import Student
from accounts.models import UserProfile


class Command(BaseCommand):
    help = 'Create login accounts for students'

    def handle(self, *args, **options):
        students = Student.objects.filter(user__isnull=True).order_by('student_id')

        if not students.exists():
            self.stdout.write(self.style.WARNING('No unlinked students found.'))
            return

        for student in students:
            username = student.student_id

            if User.objects.filter(username=username).exists():
                self.stdout.write(
                    self.style.WARNING(
                        f'Username {username} already exists. Skipping {student.first_name}.'
                    )
                )
                continue

            self.stdout.write(
                f'\nCreating account for {student.first_name} {student.last_name}'
            )
            self.stdout.write(f'Username: {username}')

            while True:
                password = getpass('Enter password: ')
                confirm = getpass('Confirm password: ')

                if password != confirm:
                    self.stdout.write(self.style.ERROR('Passwords do not match.'))
                    continue

                try:
                    validate_password(password)
                except ValidationError as error:
                    for message in error.messages:
                        self.stdout.write(self.style.ERROR(message))
                    continue

                break

            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    email=student.email,
                    password=password
                )

                profile, created = UserProfile.objects.get_or_create(user=user)
                profile.role = 'Student'
                profile.save()

                student.user = user
                student.save(update_fields=['user'])

            self.stdout.write(
                self.style.SUCCESS(f'Account created for {student.first_name}')
            )

        self.stdout.write(self.style.SUCCESS('\nStudent account setup completed.'))
