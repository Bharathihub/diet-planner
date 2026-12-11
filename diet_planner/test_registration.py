import requests
import json

# Test registration
def test_register():
    url = "http://127.0.0.1:5000/register"
    data = {
        "name": "testuser",
        "age": 25,
        "weight": 70,
        "height": 175,
        "health_conditions": "normal",
        "password": "testpass123",
        "email": "test@example.com",
        "phone": "1234567890"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Registration Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Registration error: {e}")
        return False

# Test login
def test_login():
    url = "http://127.0.0.1:5000/login"
    data = {
        "name": "testuser",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Login Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Login error: {e}")
        return False

if __name__ == "__main__":
    print("Testing registration...")
    if test_register():
        print("\nTesting login...")
        test_login()
    else:
        print("Registration failed, skipping login test")