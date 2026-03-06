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

print("=" * 60)
print("MEMBUAT/UPDATE AKUN DEMO UNTUK CV FLYTEX")
print("=" * 60)
print()

# Buat/Update Admin User (Superuser)
print("1. Membuat/Update akun Admin...")
try:
    admin = User.objects.get(username='admin')
    admin.set_password('admin123')
    admin.email = 'admin@flytex.com'
    admin.first_name = 'Administrator'
    admin.last_name = 'FLYTEX'
    admin.is_staff = True
    admin.is_superuser = True
    admin.save()
    print("   [UPDATE] Admin password direset ke: admin123")
except User.DoesNotExist:
    admin = User.objects.create_superuser(
        username='admin',
        email='admin@flytex.com',
        password='admin123',
        first_name='Administrator',
        last_name='FLYTEX'
    )
    print("   [CREATED] Admin berhasil dibuat!")

print()

# Buat/Update Customer User
print("2. Membuat/Update akun Customer...")
try:
    customer = User.objects.get(username='customer')
    customer.set_password('customer123')
    customer.email = 'customer@flytex.com'
    customer.first_name = 'John'
    customer.last_name = 'Doe'
    customer.is_staff = False
    customer.is_superuser = False
    customer.save()
    print("   [UPDATE] Customer password direset ke: customer123")
except User.DoesNotExist:
    customer = User.objects.create_user(
        username='customer',
        email='customer@flytex.com',
        password='customer123',
        first_name='John',
        last_name='Doe',
        is_staff=False
    )
    print("   [CREATED] Customer berhasil dibuat!")

print()

# Buat Customer tambahan
print("3. Membuat akun Customer tambahan...")
customers_data = [
    {'username': 'customer2', 'first_name': 'Jane', 'last_name': 'Smith', 'email': 'jane@email.com'},
    {'username': 'customer3', 'first_name': 'Bob', 'last_name': 'Wilson', 'email': 'bob@email.com'},
]

for data in customers_data:
    try:
        user = User.objects.get(username=data['username'])
        user.set_password('customer123')
        user.email = data['email']
        user.first_name = data['first_name']
        user.last_name = data['last_name']
        user.is_staff = False
        user.save()
        print(f"   [UPDATE] {data['username']} password direset")
    except User.DoesNotExist:
        User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password='customer123',
            first_name=data['first_name'],
            last_name=data['last_name'],
            is_staff=False
        )
        print(f"   [CREATED] {data['username']} berhasil dibuat!")

print()
print("=" * 60)
print("RINGKASAN AKUN YANG TERSEDIA:")
print("=" * 60)
print()
print("=" * 60)
print("ROLE: ADMIN (Dashboard Admin - Warna Indigo/Purple)")
print("=" * 60)
print("Username : admin")
print("Password : admin123")
print("Email    : admin@flytex.com")
print("Fitur    : Manajemen Produk, Inventory, Pesanan (Semua)")
print()
print("=" * 60)
print("ROLE: CUSTOMER (Dashboard Customer - Warna Teal/Cyan)")
print("=" * 60)
print("1. Customer Utama")
print("   Username : customer")
print("   Password : customer123")
print("   Email    : customer@flytex.com")
print("   Nama     : John Doe")
print()
print("2. Customer Tambahan")
print("   Username : customer2")
print("   Password : customer123")
print("   Email    : jane@email.com")
print("   Nama     : Jane Smith")
print()
print("3. Customer Tambahan")
print("   Username : customer3")
print("   Password : customer123")
print("   Email    : bob@email.com")
print("   Nama     : Bob Wilson")
print()
print("=" * 60)
print("Fitur Customer: Katalog Produk, Riwayat Pesanan, Profil")
print()
print("CARA MENGGUNAKAN:")
print("1. Buka browser ke: http://127.0.0.1:8000/")
print("2. Login dengan salah satu akun di atas")
print("3. Nikmati desain modern yang telah diperbarui!")
print("=" * 60)
