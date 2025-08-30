import requests
from twilio.rest import Client

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"
API_KEY = '7275b6bbf06366e7c9fa8549fbb29a9e'
account_sid = 'AC486265b0658b2561536b28e02ffe2cab'
auth_token = 'd5ad714334429e99ed8da54b1b41b07d'

MY_LAT = 49.444431
MY_LONG = 32.059769

weather_params = {
    "lat": MY_LAT,
    'lon': MY_LONG,
    'appid': API_KEY,
    'cnt': 4,
}

response = requests.get(OWM_ENDPOINT, params=weather_params)
response.raise_for_status()
weather_data = response.json()
# print(weather_data['list'][0]['weather'][0]['id'])

will_rain = False

for hour_data in weather_data['list']:
    condition_code = hour_data['weather'][0]['id']
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It`s gonna rain today. Remember to bring an umbrella.",
        from_="+16282147207",
        to="+380957780436",
    )
    print(message.status)