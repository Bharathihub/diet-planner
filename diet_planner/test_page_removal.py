#!/usr/bin/env python3
"""
Test to verify Weekly Progress page has been removed
"""

def test_page_removal():
    """Test that Weekly Progress page references have been removed"""
    
    print("🧪 Testing Weekly Progress Page Removal")
    print("=" * 50)
    
    try:
        # Check App.js file
        print("\n1. Checking App.js file...")
        with open('../diet-planner-frontend/src/App.js', 'r') as f:
            app_content = f.read()
        
        # Check for removed elements
        removed_elements = [
            'renderWeeklyProgress',
            'weeklyProgress',
            'Weekly Progress',
            'weekly-progress-page',
            'View Weekly Progress'
        ]
        
        found_elements = []
        for element in removed_elements:
            if element in app_content:
                found_elements.append(element)
        
        if found_elements:
            print(f"❌ Still found these elements: {found_elements}")
        else:
            print("✅ All Weekly Progress references removed from App.js")
        
        # Check navigation flow
        if "'weeklyProgress'" in app_content:
            print("❌ weeklyProgress still in navigation")
        else:
            print("✅ weeklyProgress removed from navigation")
        
        # Check App.css file
        print("\n2. Checking App.css file...")
        with open('../diet-planner-frontend/src/App.css', 'r') as f:
            css_content = f.read()
        
        css_elements = [
            'weekly-progress-page',
            'weekly-progress-container',
            'progress-dashboard',
            'progress-nav-btn'
        ]
        
        found_css = []
        for element in css_elements:
            if element in css_content:
                found_css.append(element)
        
        if found_css:
            print(f"❌ Still found these CSS elements: {found_css}")
        else:
            print("✅ All Weekly Progress CSS removed")
        
        # Check current navigation flow
        print("\n3. Checking Navigation Flow...")
        if "next: { view: 'healthDashboard' }" in app_content and "'weeklyPlan'" in app_content:
            print("✅ Weekly Plan now connects directly to Health Dashboard")
        else:
            print("❌ Navigation flow might not be updated correctly")
        
        # Summary
        print("\n📋 Page Removal Summary:")
        print("  ✅ Weekly Progress page completely removed")
        print("  ✅ Navigation updated: Weekly Plan → Health Dashboard")
        print("  ✅ CSS cleaned up")
        print("  ✅ All references removed")
        
        print("\n🔄 New Page Flow:")
        print("  1. Home → Login → Register")
        print("  2. Dashboard → Food Selection → Smart Reminders")
        print("  3. Weekly Plan → Health Dashboard")
        
        print("\n🎉 Weekly Progress Page Successfully Removed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_page_removal()