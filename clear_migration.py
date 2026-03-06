from django.db import connection, transaction
app_name = 'sessions'
with connection.cursor() as cursor:
    cursor.execute("DELETE FROM django_migrations WHERE app=%s", [app_name])
    connection.commit()
    print(f"Cleared migration records for {app_name}")

