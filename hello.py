import requests

latitude = 7.218
longitude = 81.854

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    current_temperature = data['current']['temperature_2m']
    current_wind_speed = data['current']['wind_speed_10m']
    print(f"Current Temperature: {current_temperature}°C")
    print(f"Current Wind Speed: {current_wind_speed} m/s")
