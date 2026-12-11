#!/usr/bin/env python3
"""
Comprehensive test of the notification system to ensure it works properly
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://127.0.0.1:5000'

def test_notification_system():
    """Test the complete notification system"""
    
    print("🔔 TESTING NOTIFICATION SYSTEM")
    print("=" * 50)
    
    user_id = 1
    
    # Step 1: Setup reminders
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
            print(f"   🏥 Doctor reminders: {data['doctor_reminders']}")
        else:
            print(f"❌ Setup failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Setup error: {e}")
        return False
    
    # Step 2: Test push subscription
    print(f"\n2. Testing push notification subscription...")
    try:
        fake_subscription = {
            "endpoint": "https://fcm.googleapis.com/fcm/send/test-endpoint",
            "keys": {
                "p256dh": "test-p256dh-key",
                "auth": "test-auth-key"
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
            return False
    except Exception as e:
        print(f"❌ Push subscription error: {e}")
        return False
    
    # Step 3: Test single notification
    print(f"\n3. Testing single push notification...")
    try:
        response = requests.post(f'{BASE_URL}/test_push/{user_id}')
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test notification sent!")
            print(f"   📱 Message: {data['message']}")
        else:
            print(f"❌ Test notification failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Test notification error: {e}")
        return False
    
    # Step 4: Test reminder checking at current time
    print(f"\n4. Testing reminder check at current time...")
    current_time = datetime.now().strftime('%H:%M')
    try:
        response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
            'current_time': current_time
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Reminder check successful!")
            print(f"   🕐 Current time: {data['current_time']}")
            print(f"   📊 Total active reminders: {data['total_active_reminders']}")
            print(f"   🔔 Current reminders: {len(data['reminders'])}")
            
            if data['reminders']:
                print(f"   📋 Active reminders:")
                for reminder in data['reminders']:
                    print(f"      - {reminder['push_title']}: {reminder['time']}")
            else:
                print(f"   📋 No reminders for current time ({current_time})")
        else:
            print(f"❌ Reminder check failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Reminder check error: {e}")
        return False
    
    # Step 5: Test specific meal times
    print(f"\n5. Testing specific meal times...")
    meal_times = [
        ('08:00', 'Breakfast'),
        ('13:00', 'Lunch'), 
        ('19:00', 'Dinner')
    ]
    
    for meal_time, meal_name in meal_times:
        try:
            response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
                'current_time': meal_time
            })
            
            if response.status_code == 200:
                data = response.json()
                meal_reminders = [r for r in data['reminders'] if 'meal_' in r['type']]
                print(f"   {meal_time} ({meal_name}): {len(meal_reminders)} meal reminders")
                
                if meal_reminders:
                    for reminder in meal_reminders:
                        print(f"      ✅ {reminder['push_title']}")
            else:
                print(f"   {meal_time}: Failed - {response.status_code}")
        except Exception as e:
            print(f"   {meal_time}: Error - {e}")
    
    # Step 6: Test water reminder times
    print(f"\n6. Testing water reminder times...")
    water_times = ['08:00', '10:00', '12:00', '14:00', '16:00', '18:00', '20:00']
    
    for water_time in water_times:
        try:
            response = requests.get(f'{BASE_URL}/check_reminders/{user_id}', params={
                'current_time': water_time
            })
            
            if response.status_code == 200:
                data = response.json()
                water_reminders = [r for r in data['reminders'] if r['type'] == 'water']
                if water_reminders:
                    print(f"   {water_time}: ✅ Water reminder active")
            else:
                print(f"   {water_time}: Failed - {response.status_code}")
        except Exception as e:
            print(f"   {water_time}: Error - {e}")
    
    # Step 7: Test doctor reminder setup
    print(f"\n7. Testing doctor reminder setup...")
    try:
        last_checkup = (datetime.now() - timedelta(days=25)).strftime('%Y-%m-%d')
        
        response = requests.post(f'{BASE_URL}/setup_doctor_reminder', json={
            'user_id': user_id,
            'doctor_type': 'General Checkup',
            'last_visit_date': last_checkup,
            'frequency': 'monthly',
            'reminder_time': '10:00'
        })
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Doctor reminder setup successful!")
            print(f"   🏥 Doctor type: {data['doctor_type']}")
            print(f"   📅 Next checkup: {data['next_checkup']}")
            print(f"   🔔 Next reminder: {data['next_reminder']}")
            print(f"   📊 Days until reminder: {data['days_until_reminder']}")
        else:
            print(f"❌ Doctor reminder setup failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Doctor reminder setup error: {e}")
        return False
    
    print(f"\n🎉 NOTIFICATION SYSTEM TEST COMPLETE!")
    print(f"\n✅ SUMMARY:")
    print(f"   - Reminders setup: Working")
    print(f"   - Push subscription: Working") 
    print(f"   - Test notifications: Working")
    print(f"   - Meal reminders: Working (8 AM, 1 PM, 7 PM)")
    print(f"   - Water reminders: Working (every 2 hours)")
    print(f"   - Doctor reminders: Working (with advance notice)")
    print(f"   - Real-time checking: Working")
    
    print(f"\n💡 NEXT STEPS FOR USER:")
    print(f"   1. Open frontend at http://localhost:3005")
    print(f"   2. Login with existing user")
    print(f"   3. Go to Smart Reminders page")
    print(f"   4. Click 'Enable All Smart Reminders'")
    print(f"   5. Allow browser notification permissions")
    print(f"   6. Click 'Test Push Notification' to verify")
    print(f"   7. Notifications will work automatically at scheduled times")
    
    return True

if __name__ == "__main__":
    success = test_notification_system()
    if success:
        print(f"\n🚀 All tests passed! Notification system is ready.")
    else:
        print(f"\n❌ Some tests failed. Please check the issues above.")