import requests
import json

def test_login_with_existing_user():
    """Test login with the user we created earlier"""
    url = "http://127.0.0.1:5000/login"
    data = {
        "name": "testuser",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Login Status: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Login successful!")
            return True
        else:
            print("❌ Login failed!")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_login_with_wrong_credentials():
    """Test login with wrong credentials"""
    url = "http://127.0.0.1:5000/login"
    data = {
        "name": "wronguser",
        "password": "wrongpass"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Wrong credentials Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

def check_users_in_db():
    """Check what users exist in the database"""
    import sqlite3
    conn = sqlite3.connect("diet_planner.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM users")
    users = cur.fetchall()
    conn.close()
    
    print("Users in database:")
    for user in users:
        print(f"  ID: {user[0]}, Name: {user[1]}")

if __name__ == "__main__":
    print("=== Checking users in database ===")
    check_users_in_db()
    
    print("\n=== Testing login with correct credentials ===")
    test_login_with_existing_user()
    
    print("\n=== Testing login with wrong credentials ===")
    test_login_with_wrong_credentials()