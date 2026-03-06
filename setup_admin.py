from django.contrib.auth.models import User, Group
if not Group.objects.filter(name='Admin').exists():
    Group.objects.create(name='Admin')
if not Group.objects.filter(name='Customer').exists():
    Group.objects.create(name='Customer')
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@flytex.com', 'admin123')
print('Superuser and groups created successfully')
