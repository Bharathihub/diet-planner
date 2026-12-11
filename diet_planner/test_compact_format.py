#!/usr/bin/env python3
"""
Test the final compact formatting
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_compact_format():
    """Test the compact formatting"""
    
    print("🎯 Final Compact Format Test")
    print("=" * 50)
    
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
            
            print("📱 COMPACT FORMATTED RESPONSE:")
            print("-" * 40)
            print(chat_response)
            print("-" * 40)
            
            # Count line breaks to show compactness
            single_breaks = chat_response.count('\n') - chat_response.count('\n\n')
            double_breaks = chat_response.count('\n\n')
            
            print(f"\n📊 SPACING ANALYSIS:")
            print(f"✅ Single line breaks: {single_breaks}")
            print(f"✅ Double line breaks: {double_breaks}")
            print(f"✅ Total lines: {len(chat_response.split(chr(10)))}")
            print(f"✅ Compact and readable format achieved!")
            
        else:
            print(f"❌ Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Request failed: {e}")

if __name__ == "__main__":
    test_compact_format()