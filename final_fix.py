from django.db import connection

tables_to_drop = [
    'inventory_incoming_goods',
    'inventory_incominggoods',
    'inventory_outgoing_goods',
    'inventory_outgoinggoods',
    'orders_order_item',
    'orders_orderitem',
    'orders_order',
    'orders_cart',
    'orders_cart_item',
    'products_product',
    'django_session',
    'accounts_user',
    'django_admin_log'
]

apps_to_reset = [
    'products',
    'inventory',
    'orders',
    'sessions',
    'admin'
]

with connection.cursor() as cursor:
    # Disable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
    
    # Drop tables
    cursor.execute("SHOW TABLES")
    existing_tables = [t[0] for t in cursor.fetchall()]
    
    for table in tables_to_drop:
        if table in existing_tables:
            print(f"Dropping table: {table}")
            cursor.execute(f"DROP TABLE {table}")
            
    # Clear migration history
    for app in apps_to_reset:
        print(f"Clearing migrations for: {app}")
        cursor.execute("DELETE FROM django_migrations WHERE app=%s", [app])
        
    # Re-enable foreign key checks
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    connection.commit()
    print("Database cleanup completed successfully.")
