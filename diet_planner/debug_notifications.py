#!/usr/bin/env python3
"""
Debug notification system to identify issues
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def debug_notifications():
    """Debug the complete notification system"""
    
    print("🔍 DEBUGGING NOTIFICATION SYSTEM")
    print("=" * 50)
    
    user_id = 1
    current_time = datetime.now().strftime('%H:%M')
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # Step 1: Check if reminders are set up
    print(f"\n1. Setting up reminders for user {user_id}...")
    try:
        response = requests.post(f'{BASE_URL}/setup_reminders', json={
            'user_id': user_id
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Reminders setup successful!")
            print(f"   📱 Total reminders: {data['total_reminders']}")
            print(f"   🍽️ Meal reminders: {data['meal_reminders']}")
            print(f"   💧 Water reminders: {data['water_reminders']}")
        else:
            print(f"❌ Setup failed: {response.text}")
            return
    except Exception as e:
        print(f"❌ Setup error: {e}")
        return
    
    # Step 2: Check database for active reminders
    print(f"\n2. Checking database for active reminders...")
    try:
        import sqlite3
        conn = sqlite3.connect('diet_planner.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT reminder_type, reminder_time, message, push_title, is_active
            FROM active_reminders 
            WHERE user_id = ?
            ORDER BY reminder_time
        ''', (user_id,))
        
        reminders = cursor.fetchall()
        print(f"   📊 Found {len(reminders)} reminders in database:")
        
        for reminder_type, reminder_time, message, push_title, is_active in reminders:
            status = "✅ Active" if is_active else "❌ Inactive"
            print(f"      {reminder_time} - {reminder_type}: {push_title or 'No title'} ({status})")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Database check error: {e}")
    
    # Step 3: Test current time reminders
    print(f"\n3. Testing reminders for current time ({current_time})...")
    try:
        response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
            'current_time': current_time,
            'current_date': current_date
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Reminder check successful!")
            print(f"   🕐 Current time: {data['current_time']}")
            print(f"   📅 Current date: {data['current_date']}")
            print(f"   📊 Total active reminders: {data['total_active_reminders']}")
            print(f"   🔔 Current reminders: {len(data['reminders'])}")
            
            if data['reminders']:
                for reminder in data['reminders']:
                    print(f"      - {reminder['type']}: {reminder['push_title']}")
            else:
                print(f"      No reminders for current time")
        else:
            print(f"❌ Reminder check failed: {response.text}")
    except Exception as e:
        print(f"❌ Reminder check error: {e}")
    
    # Step 4: Test specific meal times
    print(f"\n4. Testing specific meal times...")
    meal_times = ['08:00', '13:00', '19:00']
    
    for meal_time in meal_times:
        try:
            response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
                'current_time': meal_time,
                'current_date': current_date
            })
            
            if response.status_code == 200:
                data = response.json()
                meal_reminders = [r for r in data['reminders'] if 'meal_' in r['type']]
                print(f"   {meal_time}: {len(meal_reminders)} meal reminders")
                for reminder in meal_reminders:
                    print(f"      - {reminder['push_title']}: {reminder['message'][:50]}...")
            else:
                print(f"   {meal_time}: Failed - {response.status_code}")
        except Exception as e:
            print(f"   {meal_time}: Error - {e}")
    
    # Step 5: Test water reminder times
    print(f"\n5. Testing water reminder times...")
    water_times = ['08:00', '10:00', '12:00', '14:00', '16:00', '18:00', '20:00']
    
    for water_time in water_times:
        try:
            response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
                'current_time': water_time,
                'current_date': current_date
            })
            
            if response.status_code == 200:
                data = response.json()
                water_reminders = [r for r in data['reminders'] if r['type'] == 'water']
                print(f"   {water_time}: {len(water_reminders)} water reminders")
                for reminder in water_reminders:
                    print(f"      - {reminder['push_title']}: {reminder['message'][:50]}...")
            else:
                print(f"   {water_time}: Failed - {response.status_code}")
        except Exception as e:
            print(f"   {water_time}: Error - {e}")
    
    # Step 6: Test push notification subscription
    print(f"\n6. Testing push notification subscription...")
    try:
        fake_subscription = {
            "endpoint": "https://fcm.googleapis.com/fcm/send/debug-test-endpoint",
            "keys": {
                "p256dh": "debug-test-p256dh-key",
                "auth": "debug-test-auth-key"
            }
        }
        
        response = requests.post(f'{BASE_URL}/subscribe_push', json={
            'user_id': user_id,
            'subscription': fake_subscription
        })
        
        if response.status_code == 200:
            print(f"✅ Push subscription successful!")
        else:
            print(f"❌ Push subscription failed: {response.text}")
    except Exception as e:
        print(f"❌ Push subscription error: {e}")
    
    # Step 7: Test push notification sending
    print(f"\n7. Testing push notification sending...")
    try:
        response = requests.post(f'{BASE_URL}/test_push/{user_id}')
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test push notification sent!")
            print(f"   📱 Message: {data['message']}")
        else:
            print(f"❌ Test push failed: {response.text}")
    except Exception as e:
        print(f"❌ Test push error: {e}")
    
    # Step 8: Check browser notification permissions (frontend issue)
    print(f"\n8. Frontend notification checklist:")
    print(f"   📋 Things to check in browser:")
    print(f"      1. Browser notification permission granted?")
    print(f"      2. Service worker registered?")
    print(f"      3. Push subscription active?")
    print(f"      4. Browser supports notifications?")
    print(f"      5. Site running on HTTPS or localhost?")
    
    print(f"\n🔍 DEBUGGING COMPLETE!")
    print(f"\n💡 TROUBLESHOOTING STEPS:")
    print(f"   1. Check if reminders are in database")
    print(f"   2. Verify reminder times match current time")
    print(f"   3. Ensure push subscription is active")
    print(f"   4. Check browser notification permissions")
    print(f"   5. Verify service worker is running")
    print(f"   6. Test with different times manually")

if __name__ == "__main__":
    debug_notifications()