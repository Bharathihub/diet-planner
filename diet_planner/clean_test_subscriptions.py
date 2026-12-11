#!/usr/bin/env python3

import sqlite3

def clean_test_subscriptions():
    """Remove fake test push subscriptions"""
    
    conn = sqlite3.connect('diet_planner.db')
    cur = conn.cursor()
    
    print("=== CLEANING TEST PUSH SUBSCRIPTIONS ===")
    
    # Check current subscriptions
    cur.execute("SELECT user_id, endpoint FROM push_subscriptions")
    subscriptions = cur.fetchall()
    
    print(f"Found {len(subscriptions)} push subscriptions:")
    for user_id, endpoint in subscriptions:
        print(f"  User {user_id}: {endpoint[:50]}...")
    
    # Remove test subscriptions (fake endpoints)
    cur.execute("""
        DELETE FROM push_subscriptions 
        WHERE endpoint LIKE 'https://fcm.googleapis.com/fcm/send/test-%'
    """)
    
    deleted_count = cur.rowcount
    conn.commit()
    
    print(f"\nRemoved {deleted_count} test subscriptions")
    
    # Check remaining subscriptions
    cur.execute("SELECT user_id, endpoint FROM push_subscriptions")
    remaining = cur.fetchall()
    
    print(f"Remaining {len(remaining)} real subscriptions:")
    for user_id, endpoint in remaining:
        print(f"  User {user_id}: {endpoint[:50]}...")
    
    conn.close()
    print("\nCleanup complete!")

if __name__ == "__main__":
    clean_test_subscriptions()