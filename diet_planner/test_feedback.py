import requests

url = "http://127.0.0.1:5000/feedback"
data = {
    "user_id": 1,
    "rating": 5,
    "notes": "Very helpful diet plan!"
}

response = requests.post(url, json=data)
print(response.json())
