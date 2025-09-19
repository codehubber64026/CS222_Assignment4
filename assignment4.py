import requests
import json

url = "https://api.weather.gov/points/40.1934,-85.3864"
response = requests.get(url)
response.raise_for_status()  # Raise an exception for HTTP errors

data = response.json()

forecast_url = data['properties']['forecast']

forecast_response = requests.get(forecast_url)
forecast_response.raise_for_status()
forecast_data = forecast_response.json()

periods = forecast_data['properties']['periods']

for i, period in enumerate(periods[:14]):
    print(f"--- Period {i+1} ---")
    print(f"Name: {period['name']}")
    print(f"Temperature: {period['temperature']} {period['temperatureUnit']}")
    print(f"Detailed Forecast: {period['detailedForecast']}")
    print()