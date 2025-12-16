"""
Data Migration Script - SQLite to MySQL
Migrates existing data from SQLite to XAMPP MySQL database
"""

import sqlite3
import mysql.connector
from db_config import MYSQL_CONFIG


def migrate_data():
    """Migrate data from SQLite to MySQL"""
    print("=" * 60)
    print("Smart Study Hub - Database Migration")
    print("SQLite → MySQL (XAMPP)")
    print("=" * 60)
    print()

    # Connect to SQLite
    print("1. Connecting to SQLite database...")
    try:
        sqlite_conn = sqlite3.connect('database/smartstudyhub.db')
        sqlite_conn.row_factory = sqlite3.Row
        sqlite_cursor = sqlite_conn.cursor()
        print("   ✓ SQLite connected")
    except Exception as e:
        print(f"   ✗ SQLite connection failed: {e}")
        print("   Skipping migration (no existing data)")
        return

    # Connect to MySQL
    print("\n2. Connecting to MySQL database...")
    try:
        mysql_conn = mysql.connector.connect(**MYSQL_CONFIG)
        mysql_cursor = mysql_conn.cursor()
        print("   ✓ MySQL connected")
    except Exception as e:
        print(f"   ✗ MySQL connection failed: {e}")
        print("   Please ensure XAMPP MySQL is running")
        print("   And database 'smartstudyhub' exists")
        return

    tables = ['users', 'study_materials', 'quizzes',
              'discussions', 'discussion_replies', 'career_guidance']

    for table in tables:
        print(f"\n3. Migrating table: {table}")
        try:
            # Get data from SQLite
            sqlite_cursor.execute(f"SELECT * FROM {table}")
            rows = sqlite_cursor.fetchall()

            if not rows:
                print(f"   → No data in {table}")
                continue

            # Get column names
            columns = [description[0]
                       for description in sqlite_cursor.description]

            # Skip auto-increment ID if it exists
            if 'id' in columns and len(rows) > 0:
                # Get non-id columns
                insert_columns = [col for col in columns if col != 'id']
                placeholders = ', '.join(['%s'] * len(insert_columns))
                column_names = ', '.join(insert_columns)

                insert_query = f"INSERT IGNORE INTO {table} ({column_names}) VALUES ({placeholders})"

                # Prepare data (exclude id column)
                data_to_insert = []
                for row in rows:
                    row_dict = dict(row)
                    row_data = [row_dict[col] for col in insert_columns]
                    data_to_insert.append(tuple(row_data))

                # Insert into MySQL
                mysql_cursor.executemany(insert_query, data_to_insert)
                mysql_conn.commit()

                print(f"   ✓ Migrated {len(rows)} rows")

        except Exception as e:
            print(f"   ✗ Error migrating {table}: {e}")
            continue

    # Close connections
    sqlite_conn.close()
    mysql_conn.close()

    print()
    print("=" * 60)
    print("Migration completed!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Verify data in phpMyAdmin: http://localhost/phpmyadmin")
    print("2. Start application: python app.py or start_production.bat")
    print()


if __name__ == '__main__':
    migrate_data()
