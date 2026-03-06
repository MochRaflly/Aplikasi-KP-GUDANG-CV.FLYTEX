# -*- coding: utf-8 -*-
import os
import sys
import django

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'flytex.settings')
django.setup()

from django.contrib.auth.models import User

# Buat Admin User (Superuser)
print("Membuat akun Admin...")
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@flytex.com',
        password='admin123',
        first_name='Admin',
        last_name='FLYTEX'
    )
    print("[OK] Admin berhasil dibuat!")
    print("  Username: admin")
    print("  Password: admin123")
    print("  Email: admin@flytex.com")
else:
    print("[INFO] Admin sudah ada")

print()

# Buat Customer User
print("Membuat akun Customer...")
if not User.objects.filter(username='customer').exists():
    customer = User.objects.create_user(
        username='customer',
        email='customer@flytex.com',
        password='customer123',
        first_name='John',
        last_name='Doe',
        is_staff=False
    )
    print("[OK] Customer berhasil dibuat!")
    print("  Username: customer")
    print("  Password: customer123")
    print("  Email: customer@flytex.com")
else:
    print("[INFO] Customer sudah ada")

print()
print("=" * 50)
print("RINGKASAN AKUN:")
print("=" * 50)
print()
print("ADMIN ACCOUNT (Dashboard Admin)")
print("   Username: admin")
print("   Password: admin123")
print("   Role: Superuser/Staff")
print()
print("CUSTOMER ACCOUNT (Dashboard Customer)")
print("   Username: customer")
print("   Password: customer123")
print("   Role: Customer")
print()
print("Akses aplikasi di: http://127.0.0.1:8000/")
print("=" * 50)
