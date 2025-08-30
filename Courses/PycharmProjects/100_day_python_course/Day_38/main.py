import requests
from datetime import datetime
from requests.auth import HTTPBasicAuth

API_KEY = '5f1e52e71eac84c49a30e5206eda4119'
APP_ID = '78ff1f5d'

GENDER = 'male'
WEIGHT = '55'
HEIGHT = '179'
AGE = '19'

exercise_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
sheet_endpoint = 'https://api.sheety.co/90abd7282a0b237b2d94ab49ed297abb/workoutTracking/workouts'

headers = {
    'x-app-id': APP_ID,
    'x-app-key': API_KEY,
}

exercise_text = input('Tell me which exercise you did: ')

params = {
    'query': exercise_text,
    'gender': GENDER,
    'weight_kg': WEIGHT,
    'height_cm': HEIGHT,
    'age': AGE,
}

response = requests.post(exercise_endpoint, json=params, headers=headers)
result = response.json()

today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    sheet_response = requests.post(sheet_endpoint, json=sheet_inputs, auth=('andrii', 'pasword03',))

    print(sheet_response.text)