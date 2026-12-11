import requests
import json

def create_demo_users():
    """Create some demo users for testing"""
    users = [
        {
            "name": "john",
            "age": 25,
            "weight": 70,
            "height": 175,
            "health_conditions": "normal",
            "password": "password123",
            "email": "john@example.com",
            "phone": "1234567890"
        },
        {
            "name": "admin",
            "age": 30,
            "weight": 75,
            "height": 180,
            "health_conditions": "diabetes",
            "password": "admin123",
            "email": "admin@example.com",
            "phone": "0987654321"
        }
    ]
    
    for user in users:
        try:
            response = requests.post('http://127.0.0.1:5000/register', json=user)
            if response.status_code == 200:
                print(f"✅ Created user: {user['name']}")
            else:
                print(f"❌ Failed to create user {user['name']}: {response.json()}")
        except Exception as e:
            print(f"❌ Error creating user {user['name']}: {e}")

if __name__ == "__main__":
    create_demo_users()