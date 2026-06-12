import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Tạo hoặc cập nhật tài khoản admin mặc định cho website Deal 1K.'

    def handle(self, *args, **options):
        username = os.environ.get('DEFAULT_ADMIN_USERNAME', 'vietlep5')
        password = os.environ.get('DEFAULT_ADMIN_PASSWORD', 'abc')
        email = os.environ.get('DEFAULT_ADMIN_EMAIL', '')
        reset_password = os.environ.get('RESET_DEFAULT_ADMIN_PASSWORD', 'True').lower() in (
            '1', 'true', 'yes', 'on'
        )

        User = get_user_model()
        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                'email': email,
                'is_staff': True,
                'is_superuser': True,
                'is_active': True,
            }
        )

        changed = False
        if not user.is_staff:
            user.is_staff = True
            changed = True
        if not user.is_superuser:
            user.is_superuser = True
            changed = True
        if not user.is_active:
            user.is_active = True
            changed = True
        if email and user.email != email:
            user.email = email
            changed = True

        if created or reset_password:
            user.set_password(password)
            changed = True

        if changed:
            user.save()

        if created:
            self.stdout.write(self.style.SUCCESS('Đã tạo tài khoản admin mặc định.'))
        else:
            self.stdout.write(self.style.SUCCESS('Tài khoản admin mặc định đã sẵn sàng.'))
