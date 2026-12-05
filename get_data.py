import requests
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import os

latitude = 7.218
longitude = 81.854

url = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude={latitude}&longitude={longitude}"
    f"&daily=temperature_2m_max,temperature_2m_min"
    f"&past_days=7&timezone=auto"
)

today = datetime.now()
week_ago = today - timedelta(days=7)

start_date = week_ago.strftime("%d-%m-%Y")
end_date = today.strftime("%d-%m-%Y")

response = requests.get(url)
data = response.json()
print(data)

daily_data = data['daily']

df = pd.DataFrame({
    'date':daily_data['time'],
    'max_temp':daily_data['temperature_2m_max'],
    'min_temperature':daily_data['temperature_2m_min']
})

df['date'] = pd.to_datetime(df['date'])

print(df)

plt.figure(figsize=(10, 5))
plt.plot(df['date'], df['max_temp'], label='Max Temperature', color='red')
plt.plot(df['date'], df['min_temperature'], label='Min Temperature', color='blue')
plt.title('Daily Max and Min Temperatures for the Past Week')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('weather_plot.png')

if not os.path.exists('data'):
    os.makedirs('data')

df.to_csv('data/weather_data.csv', index=False)
print("Data saved to weather_data.csv")