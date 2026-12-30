import os
import django
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Rydexa.settings')
django.setup()

call_command('migrate', interactive=False)

from django.contrib.auth.models import User

name = os.environ.get('ADMIN_USERNAME')
password = os.environ.get('ADMIN_PASSWORD')
if name and password and not User.objects.filter(username=name).exists():
    User.objects.create_superuser(name, '', password)