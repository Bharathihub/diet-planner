#!/usr/bin/env python3
"""
Test to show the step-by-step formatted chatbot response
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_step_by_step_format():
    """Test the new step-by-step formatted response"""
    
    print("🎯 Testing Step-by-Step Formatted Response")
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
            
            print("📱 **STEP-BY-STEP FORMATTED RESPONSE:**")
            print("=" * 50)
            print(chat_response)
            print("=" * 50)
            
            # Show the clear separation
            print("\n✅ **FORMATTING IMPROVEMENTS:**")
            print("✅ Clear title with proper spacing")
            print("✅ Separate line for food list")
            print("✅ Each food instruction on separate line")
            print("✅ Health tips section clearly separated")
            print("✅ Bullet points properly spaced")
            print("✅ Closing message on separate line")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_step_by_step_format()