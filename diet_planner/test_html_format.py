#!/usr/bin/env python3
"""
Test the HTML formatted chatbot response
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_html_format():
    """Test the HTML formatted response"""
    
    print("🎯 Testing HTML Formatted Response")
    print("=" * 60)
    
    # Test with Sunday breakfast
    chat_data = {
        "message": "help me cook breakfast food",
        "user_id": 1,
        "current_day": "Sunday"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/chat", json=chat_data)
        
        if response.status_code == 200:
            result = response.json()
            chat_response = result.get("response", "")
            
            print("📱 **HTML FORMATTED RESPONSE:**")
            print("=" * 50)
            print(chat_response)
            print("=" * 50)
            
            # Check for HTML breaks
            if "<br>" in chat_response:
                print("\n✅ **HTML LINE BREAKS DETECTED:**")
                print("✅ Response contains <br> tags for proper frontend formatting")
                print("✅ Frontend should now display step-by-step format")
            else:
                print("\n❌ No HTML line breaks found")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_html_format()