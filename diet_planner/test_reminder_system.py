#!/usr/bin/env python3

import requests
import json
from datetime import datetime, timedelta

def test_reminder_system():
    base_url = "http://127.0.0.1:5000"
    
    print("=== TESTING REMINDER SYSTEM ===")
    print(f"Current server time: {datetime.now().strftime('%H:%M:%S')}")
    
    # Test with existing user (ID 12 from previous tests)
    user_id = 12
    
    print("\n1. Testing current reminder check...")
    try:
        current_time = datetime.now().strftime("%H:%M")
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        response = requests.get(f"{base_url}/check_reminders/{user_id}?current_time={current_time}&current_date={current_date}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Reminder check successful")
            print(f"   Current time: {data['current_time']}")
            print(f"   Current date: {data['current_date']}")
            print(f"   Active reminders: {data['total_active_reminders']}")
            print(f"   Reminders to show: {len(data['reminders'])}")
            
            if data['reminders']:
                for reminder in data['reminders']:
                    print(f"   - {reminder['type']}: {reminder['message']}")
        else:
            print(f"❌ Failed: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n2. Setting up comprehensive reminders...")
    try:
        response = requests.post(f"{base_url}/setup_reminders", json={"user_id": user_id})
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Reminders setup successful")
            print(f"   Meal reminders: {data['meal_reminders']}")
            print(f"   Water reminders: {data['water_reminders']}")
            print(f"   Daily calorie goal: {data['daily_calorie_goal']}")
        else:
            print(f"❌ Setup failed: {response.text}")
    except Exception as e:
        print(f"❌ Setup error: {e}")
    
    print("\n3. Setting up test reminder for 1 minute from now...")
    try:
        test_time = (datetime.now() + timedelta(minutes=1)).strftime("%H:%M")
        response = requests.post(f"{base_url}/setup_test_reminder", json={
            "user_id": user_id,
            "test_time": test_time
        })
        if response.status_code == 200:
            print(f"✅ Test reminder set for {test_time}")
            print(f"   You should get a notification at {test_time}")
        else:
            print(f"❌ Test reminder failed: {response.text}")
    except Exception as e:
        print(f"❌ Test reminder error: {e}")
    
    print("\n4. Checking if test reminder is active...")
    try:
        response = requests.get(f"{base_url}/check_reminders/{user_id}?current_time={test_time}&current_date={current_date}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Test reminder check at {test_time}")
            print(f"   Reminders found: {len(data['reminders'])}")
            
            for reminder in data['reminders']:
                if reminder['type'] == 'test':
                    print(f"   🧪 Test reminder ready: {reminder['message']}")
        else:
            print(f"❌ Test check failed: {response.text}")
    except Exception as e:
        print(f"❌ Test check error: {e}")
    
    print(f"\n=== INSTRUCTIONS ===")
    print(f"1. Open your browser and go to http://localhost:3002")
    print(f"2. Login with any existing user")
    print(f"3. Go to Smart Reminders page")
    print(f"4. Click 'Test Reminder (1 min from now)' button")
    print(f"5. Wait 1 minute - you should get:")
    print(f"   - Browser notification (if permissions granted)")
    print(f"   - In-app notification")
    print(f"   - Sound alert")
    print(f"6. The system checks every 30 seconds for accuracy")
    print(f"\nCurrent time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"Test reminder will trigger at: {test_time}")

if __name__ == "__main__":
    test_reminder_system()