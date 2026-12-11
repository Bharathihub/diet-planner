#!/usr/bin/env python3
import requests

response = requests.get('http://127.0.0.1:5000/get_weekly_dashboard/1')
data = response.json()['weekly_dashboard']

print(f"🎯 {data['goal_percentage']}% Weekly Goal")
print(f"🔥 {data['total_calories_consumed']}/{data['target_calories']} kcal consumed this week")
print(f"🍽️ {data['total_meals_consumed']}/{data['total_possible_meals']} meals consumed")

# Show daily breakdown in Sun-Sat order
days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
print("\n📊 Daily Breakdown (Sun-Sat):")
for day in days:
    if day in data['daily_breakdown']:
        day_data = data['daily_breakdown'][day]
        status = "🟢" if day_data['is_complete'] else "🔵"
        print(f"   {status} {day[:3]}: {day_data['meals_consumed']}/3")