"""
Weather Forecast Notifier with Twilio SMS
----------------------------------------

This script fetches short-term weather forecast data from the
OpenWeatherMap (OWM) API and sends concise SMS alerts using Twilio.  

Features:
- Detects thunderstorms, rain, and snow.
- Simplifies forecast messages (e.g., "🌧️ Rain at 15:00 → Bring an umbrella").
- Falls back to "Clear" if no precipitation is forecasted.
- Automatically sends the forecast summary as SMS via Twilio.

Requirements:
- requests
- twilio

Configuration:
- Store sensitive keys and numbers in `config.py`:
    LATITUDE, LONGITUDE
    OWM_API_KEY, OWM_ENDPOINT
    TWILIO_ACC_SID, TWILIO_AUTH_TOKEN
    SENDER_PHONE_NUMBER, RECEIVER_PHONE_NUMBER
"""

# Importing libraries
import requests
from twilio.rest import Client  # type: ignore
from config import (
    LATITUDE, LONGITUDE, 
    OWM_API_KEY, OWM_ENDPOINT, 
    TWILIO_ACC_SID, TWILIO_AUTH_TOKEN, 
    SENDER_PHONE_NUMBER, RECEIVER_PHONE_NUMBER
)

# ---------------------------
# Fetch Weather Forecast
# ---------------------------
parameter = {
    "lat": LATITUDE,
    "lon": LONGITUDE,
    "appid": OWM_API_KEY,
    "cnt": 4,          # Number of forecast periods to fetch (e.g., next 12 hours if 3h intervals)
    "units": "metric"  # Use Celsius
}

# Send request to OWM
response = requests.get(
    url=OWM_ENDPOINT,
    params=parameter,
    timeout=10
)
response.raise_for_status()  # Raise error if request fails

# Parse JSON response
data = response.json()
weather_data = data.get("list", [])

# ---------------------------
# Categorize Weather Codes
# ---------------------------
rain_forecasts = []   # store drizzle/rain data
snow_forecasts = []   # store snow data
storm_forecasts = []  # store thunderstorm data

for entry in weather_data:
    code = entry["weather"][0]["id"]
    desc = entry["weather"][0]["description"]
    time_txt = entry["dt_txt"]          # forecast timestamp
    temp_c = entry["main"]["temp"]      # temperature in Celsius

    # Categorize based on weather condition codes
    if code < 300:       # Thunderstorm
        storm_forecasts.append((time_txt, desc, temp_c))
    elif code < 600:     # Drizzle / Rain
        rain_forecasts.append((time_txt, desc, temp_c))
    elif code < 700:     # Snow
        snow_forecasts.append((time_txt, desc, temp_c))

# ---------------------------
# Build Forecast Messages
# ---------------------------
messages = []

if storm_forecasts:
    times = ", ".join(t.split(" ")[1][:5] for t, _, _ in storm_forecasts)
    msg = f"⛈️ Thunderstorm at {times}"
    print(msg)
    messages.append(msg)

if rain_forecasts:
    times = ", ".join(t.split(" ")[1][:5] for t, _, _ in rain_forecasts)
    msg = f"🌧️ Rain at {times} → Bring an umbrella"
    print(msg)
    messages.append(msg)

if snow_forecasts:
    times = ", ".join(t.split(" ")[1][:5] for t, _, _ in snow_forecasts)
    msg = f"❄️ Snow at {times}"
    print(msg)
    messages.append(msg)

if not (storm_forecasts or rain_forecasts or snow_forecasts):
    if weather_data:
        msg = f"✅ Clear from {weather_data[0]['dt_txt']} to {weather_data[-1]['dt_txt']}"
    else:
        msg = "⚠️ No forecast data available."
    print(msg)
    messages.append(msg)

# ---------------------------
# Send SMS via Twilio
# ---------------------------
if messages:
    client = Client(TWILIO_ACC_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        from_=SENDER_PHONE_NUMBER,
        body="\n".join(messages),
        to=RECEIVER_PHONE_NUMBER
    )
    print("📩 SMS sent:", message.sid, "| Status:", message.status)
