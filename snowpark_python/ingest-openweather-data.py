
import os
import json
import requests
from datetime import datetime, timezone

# OpenWeather API configuration
API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    raise ValueError("OPENWEATHER_API_KEY is not set")

API_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

# Kochi location
CITY = "Kochi"
LATITUDE = 9.9312
LONGITUDE = 76.2673

params = {
    "lat": LATITUDE,
    "lon": LONGITUDE,
    "appid": API_KEY
}

try:
    response = requests.get(
        API_URL,
        params=params,
        timeout=(15, 45)
    )

    response.raise_for_status()
    api_data = response.json()

    # Prepare project data
    output_data = {
        "city": CITY,
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "source": "OpenWeather Air Pollution API",
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "api_response": api_data
    }

    # Save JSON file
    filename = "openweather_kochi.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(output_data, file, indent=4)

    print("API data retrieved successfully!")
    print("City:", CITY)
    print("AQI:", api_data["list"][0]["main"]["aqi"])
    print("JSON file created:", filename)

except requests.exceptions.RequestException as e:
    print("API request failed:", e)

except (KeyError, IndexError, TypeError) as e:
    print("Unexpected API response:", e)
