import requests
import json

def test_chatbot_api():
    """Test the AI chatbot API endpoint"""
    
    url = "http://127.0.0.1:5000/chat"
    
    # Test cases
    test_messages = [
        {
            "message": "How to cook broccoli?",
            "user_id": 1,
            "context": {}
        },
        {
            "message": "Chicken recipe for diabetes",
            "user_id": 5,  # diabetic user
            "context": {}
        },
        {
            "message": "What are the benefits of brown rice?",
            "user_id": 1,
            "context": {}
        },
        {
            "message": "Hello",
            "user_id": 1,
            "context": {}
        }
    ]
    
    print("=== AI CHATBOT API TESTS ===\n")
    
    for i, test_case in enumerate(test_messages, 1):
        print(f"Test {i}: {test_case['message']}")
        
        try:
            response = requests.post(url, json=test_case)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Status: {response.status_code}")
                print(f"User Condition: {data.get('user_condition', 'N/A')}")
                print(f"Response: {data.get('response', 'No response')[:100]}...")
                print()
            else:
                print(f"❌ Status: {response.status_code}")
                print(f"Error: {response.json()}")
                print()
                
        except Exception as e:
            print(f"❌ Error: {e}")
            print()

if __name__ == "__main__":
    test_chatbot_api()