from django.db import connection
from django.contrib.auth.models import User, Group

def run_reset():
    with connection.cursor() as cursor:
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # Get all table names
        cursor.execute("SHOW TABLES")
        tables = [t[0] for t in cursor.fetchall()]
        
        # Drop all tables
        for table in tables:
            print(f"Dropping table: {table}")
            cursor.execute(f"DROP TABLE IF EXISTS {table}")
            
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        connection.commit()
    print("All tables dropped successfully.")

if __name__ == "__main__":
    run_reset()
