#!/usr/bin/env python3
"""
Migrate database to add new columns for enhanced reminders and doctor appointments
"""

import sqlite3

def migrate_database():
    """Add new columns to active_reminders and doctor_appointments tables"""
    
    print("🔄 MIGRATING DATABASE SCHEMA")
    print("=" * 40)
    
    conn = sqlite3.connect('diet_planner.db')
    cursor = conn.cursor()
    
    try:
        # Migrate active_reminders table
        print("\n📊 Migrating active_reminders table...")
        cursor.execute("PRAGMA table_info(active_reminders)")
        columns = cursor.fetchall()
        existing_columns = [col[1] for col in columns]
        
        print(f"   Current columns: {existing_columns}")
        
        # Add missing columns if they don't exist
        new_columns = [
            ('message', 'TEXT'),
            ('push_title', 'TEXT'),
            ('push_body', 'TEXT'),
            ('action_data', 'TEXT')
        ]
        
        for column_name, column_type in new_columns:
            if column_name not in existing_columns:
                print(f"   ➕ Adding column: {column_name}")
                cursor.execute(f'ALTER TABLE active_reminders ADD COLUMN {column_name} {column_type}')
            else:
                print(f"   ✅ Column exists: {column_name}")
        
        # Migrate doctor_appointments table
        print("\n🏥 Migrating doctor_appointments table...")
        cursor.execute("PRAGMA table_info(doctor_appointments)")
        columns = cursor.fetchall()
        existing_columns = [col[1] for col in columns]
        
        print(f"   Current columns: {existing_columns}")
        
        # Add missing columns for doctor appointments
        doctor_columns = [
            ('appointment_date', 'TEXT'),
            ('appointment_time', 'TEXT'),
            ('doctor_type', 'TEXT'),
            ('frequency', 'TEXT'),
            ('last_visit_date', 'TEXT'),
            ('next_reminder_date', 'TEXT'),
            ('is_active', 'BOOLEAN DEFAULT 1')
        ]
        
        for column_name, column_type in doctor_columns:
            if column_name not in existing_columns:
                print(f"   ➕ Adding column: {column_name}")
                cursor.execute(f'ALTER TABLE doctor_appointments ADD COLUMN {column_name} {column_type}')
            else:
                print(f"   ✅ Column exists: {column_name}")
        
        # Verify the schemas
        print("\n📊 Final schemas:")
        cursor.execute("PRAGMA table_info(active_reminders)")
        columns = cursor.fetchall()
        updated_columns = [col[1] for col in columns]
        print(f"   active_reminders: {updated_columns}")
        
        cursor.execute("PRAGMA table_info(doctor_appointments)")
        columns = cursor.fetchall()
        doctor_columns = [col[1] for col in columns]
        print(f"   doctor_appointments: {doctor_columns}")
        
        conn.commit()
        print("\n✅ Database migration completed successfully!")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        conn.rollback()
    
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()