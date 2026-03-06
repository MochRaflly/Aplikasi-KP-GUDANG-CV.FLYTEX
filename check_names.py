from django.apps import apps
from django.db import connection

print("--- EXPECTED TABLES ---")
for app_config in apps.get_app_configs():
    if app_config.name in ['accounts', 'products', 'inventory', 'orders', 'api', 'sessions']:
        for model in app_config.get_models():
            print(f"{app_config.name}.{model.__name__}: {model._meta.db_table}")

print("\n--- ACTUAL TABLES ---")
with connection.cursor() as cursor:
    cursor.execute("SHOW TABLES")
    for table in cursor.fetchall():
        print(table[0])
