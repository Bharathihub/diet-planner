import requests

url = "http://127.0.0.1:5000/register"
data = {
    "name": "Bharathi",
    "age": 25,
    "weight": 70,
    "height": 165,
    "activity_level": "moderate",
    "health_conditions": "none"
}

response = requests.post(url, json=data)
print(response.json())
