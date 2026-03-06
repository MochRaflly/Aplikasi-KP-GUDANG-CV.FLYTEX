from django.db import connection
with connection.cursor() as cursor:
    cursor.execute('SHOW TABLES')
    tables = [table[0] for table in cursor.fetchall()]
    print(f"TABLES_START")
    for table in tables:
        print(table)
    print(f"TABLES_END")
