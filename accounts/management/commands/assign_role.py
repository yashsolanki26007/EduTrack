from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile


class Command(BaseCommand):

    help = 'Assign a role to a user'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str)
        parser.add_argument('role', type=str)

    def handle(self, *args, **options):

        username = options['username']
        role = options['role']

        if role not in ['Admin', 'Teacher', 'Student']:
            self.stdout.write(self.style.ERROR('Invalid role'))
            return

        try:
            user = User.objects.get(username=username)
            profile, created = UserProfile.objects.get_or_create(
                user=user
            )

            profile.role = role
            profile.save()

            self.stdout.write(
                self.style.SUCCESS(
                    f'{username} successfully assigned {role} role'
                )
            )

        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR('User not found'))
