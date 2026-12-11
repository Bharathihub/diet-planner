#!/usr/bin/env python3
"""
Simple test to check if Flask endpoints are working
"""

import requests

BASE_URL = 'http://127.0.0.1:5000'

def test_simple_endpoints():
    """Test basic Flask endpoints"""
    
    print("🧪 Testing Basic Flask Endpoints")
    print("=" * 40)
    
    # Test 1: Test home endpoint
    print("\n1. Testing home endpoint...")
    try:
        response = requests.get(f'{BASE_URL}/')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Home endpoint working")
        else:
            print(f"   ❌ Home endpoint failed: {response.text[:100]}")
    except Exception as e:
        print(f"   ❌ Home endpoint error: {e}")
    
    # Test 2: Test weekly dashboard (known working endpoint)
    print("\n2. Testing weekly dashboard endpoint...")
    try:
        response = requests.get(f'{BASE_URL}/get_weekly_dashboard/1')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Weekly dashboard working")
        else:
            print(f"   ❌ Weekly dashboard failed: {response.text[:100]}")
    except Exception as e:
        print(f"   ❌ Weekly dashboard error: {e}")
    
    # Test 3: Test setup_reminders endpoint
    print("\n3. Testing setup_reminders endpoint...")
    try:
        response = requests.post(f'{BASE_URL}/setup_reminders', json={'user_id': 1})
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Setup reminders working")
            print(f"   Response: {response.json()}")
        else:
            print(f"   ❌ Setup reminders failed: {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Setup reminders error: {e}")
    
    # Test 4: List all available endpoints
    print("\n4. Testing available endpoints...")
    endpoints_to_test = [
        '/mark_water_consumed',
        '/test_push/1',
        '/subscribe_push',
        '/setup_doctor_reminder'
    ]
    
    for endpoint in endpoints_to_test:
        try:
            if endpoint.startswith('/test_push'):
                response = requests.post(f'{BASE_URL}{endpoint}')
            elif endpoint == '/mark_water_consumed':
                response = requests.post(f'{BASE_URL}{endpoint}', json={'user_id': 1})
            elif endpoint == '/subscribe_push':
                response = requests.post(f'{BASE_URL}{endpoint}', json={'user_id': 1, 'subscription': {}})
            elif endpoint == '/setup_doctor_reminder':
                response = requests.post(f'{BASE_URL}{endpoint}', json={'user_id': 1, 'last_visit_date': '2025-12-01'})
            
            print(f"   {endpoint}: {response.status_code}")
        except Exception as e:
            print(f"   {endpoint}: ERROR - {e}")

if __name__ == "__main__":
    test_simple_endpoints()