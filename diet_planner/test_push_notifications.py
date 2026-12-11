#!/usr/bin/env python3

import requests
import json

def test_push_notifications():
    """Test the push notification system"""
    
    base_url = "http://localhost:5000"
    user_id = 50  # Test with user 50
    
    print("=== TESTING PUSH NOTIFICATION SYSTEM ===")
    
    # Test 1: Check if push subscription endpoint works
    print("\n1. Testing push subscription endpoint...")
    try:
        # Simulate a push subscription (this would normally come from the browser)
        fake_subscription = {
            "endpoint": "https://fcm.googleapis.com/fcm/send/test-endpoint",
            "keys": {
                "p256dh": "test-p256dh-key",
                "auth": "test-auth-key"
            }
        }
        
        response = requests.post(f"{base_url}/subscribe_push", json={
            "user_id": user_id,
            "subscription": fake_subscription
        })
        
        if response.status_code == 200:
            print("✅ Push subscription endpoint working")
        else:
            print(f"❌ Push subscription failed: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Push subscription test failed: {e}")
    
    # Test 2: Test push notification sending (will fail without real subscription but should show proper error handling)
    print("\n2. Testing push notification sending...")
    try:
        response = requests.post(f"{base_url}/test_push/{user_id}")
        
        if response.status_code == 200:
            print("✅ Push notification sent successfully")
        elif response.status_code == 404:
            print("⚠️ No push subscription found (expected for test)")
        else:
            print(f"❌ Push notification failed: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Push notification test failed: {e}")
    
    # Test 3: Check database table creation
    print("\n3. Checking database table...")
    try:
        import sqlite3
        conn = sqlite3.connect('diet_planner.db')
        cur = conn.cursor()
        
        # Check if push_subscriptions table exists
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='push_subscriptions'")
        table_exists = cur.fetchone()
        
        if table_exists:
            print("✅ push_subscriptions table exists")
            
            # Check table structure
            cur.execute("PRAGMA table_info(push_subscriptions)")
            columns = cur.fetchall()
            print(f"   Columns: {[col[1] for col in columns]}")
        else:
            print("❌ push_subscriptions table not found")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Database check failed: {e}")
    
    print("\n=== PUSH NOTIFICATION TEST COMPLETE ===")
    print("Note: Actual push notifications require:")
    print("1. HTTPS connection (for service worker)")
    print("2. Real browser subscription")
    print("3. User permission granted")
    print("4. Valid VAPID keys")

if __name__ == "__main__":
    test_push_notifications()