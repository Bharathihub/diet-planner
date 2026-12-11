#!/usr/bin/env python3
"""
Test the improved formatting with reduced gaps and no bold symbols
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_improved_format():
    """Test the improved formatting"""
    
    print("🎯 Testing Improved Format (Reduced Gaps + No Bold)")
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
            
            print("📱 **IMPROVED FORMATTED RESPONSE:**")
            print("=" * 50)
            print(chat_response)
            print("=" * 50)
            
            # Check improvements
            improvements = [
                ("No bold symbols", "**" not in chat_response),
                ("Reduced gaps", chat_response.count('\n\n') <= 3),
                ("Clean food names", "🍌 Banana:" in chat_response),
                ("Clean tips section", "💡 Sunday Breakfast Tips for bp:" in chat_response),
                ("Proper spacing", "Let me guide you through preparing each item:" in chat_response)
            ]
            
            print("\n✅ **IMPROVEMENTS VERIFIED:**")
            for improvement, passed in improvements:
                status = "✅" if passed else "❌"
                print(f"{status} {improvement}")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_improved_format()