#!/usr/bin/env python3
import requests

response = requests.get('http://127.0.0.1:5000/get_weekly_dashboard/1')
data = response.json()['weekly_dashboard']

print(f"🎯 {data['goal_percentage']}% Weekly Goal")
print(f"🔥 {data['total_calories_consumed']}/{data['target_calories']} kcal consumed this week")
print(f"🍽️ {data['total_meals_consumed']}/{data['total_possible_meals']} meals consumed")
print("📊 Daily breakdown:")
for day, info in data['daily_breakdown'].items():
    meals = info['meals_consumed']
    status = "🟢" if info['is_complete'] else "🔵"
    height = "FULL" if meals == 3 else ("MEDIUM" if meals == 2 else ("SHORT" if meals == 1 else "NONE"))
    print(f"   {status} {day}: {meals}/3 ({height})")