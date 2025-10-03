# 🌦️ Weather Forecast Notifier with Twilio SMS

This Python project fetches short-term weather forecasts from the **OpenWeatherMap (OWM) API** and sends concise alerts via **Twilio SMS**.  
It helps you know if you need to bring an umbrella, expect thunderstorms, or prepare for snow ❄️.

---

## ✨ Features

- Fetches 4 upcoming forecast periods (3h intervals → ~12h ahead).
- Detects and categorizes:
  - ⛈️ Thunderstorms
  - 🌧️ Rain (with umbrella reminder)
  - ❄️ Snow
- Concise and emoji-enhanced SMS messages:
  - 🌧️ Rain at 06:00, 09:00 → Bring an umbrella
  - ⛈️ Thunderstorm at 12:00
  - ✅ Clear from 15:00 to 21:00
- Sends alerts automatically via Twilio SMS.

---

## 📂 Project Structure

```bash
.
├── config.py # Stores API keys, tokens, and phone numbers
├── main.py # Main script (fetch + parse + notify)
├── README.md # Documentation (this file)
└── requirements.txt # Dependencies
```

---

## ⚙️ Setup & Installation

1. **Clone the repo**

   ```bash
   git clone https://github.com/fxf28/weather-sms-notifier.git
   cd weather-sms-notifier
   ```

2. **Create a virtual environment (conda or venv)**

   Conda

   ```bash
   conda create -n weather-sms python=3.11 -y
   conda activate weather-sms
   ```

   Venv

   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**

   Conda

   ```bash
   conda install --file requirements.txt
   ```

   Venv

   ```bash
   pip install -r requirements.txt
   ```

---

## 🔑 Configuration

Create a config.py file in the project root:

```python
# config.py
LATITUDE = "YOUR_LAT"
LONGITUDE = "YOUR_LON"
OWM_API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"
OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/forecast"

TWILIO_ACC_SID = "YOUR_TWILIO_ACCOUNT_SID"
TWILIO_AUTH_TOKEN = "YOUR_TWILIO_AUTH_TOKEN"
SENDER_PHONE_NUMBER = "+XXXXXXXXXX"   # Twilio number
RECEIVER_PHONE_NUMBER = "+XXXXXXXXXX" # Your number
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

```vbnet
🌧️ Rain at 06:00 → Bring an umbrella
✅ Clear from 09:00 to 18:00
📩 SMS sent: SMXXXXXXXXXXXXXXXX | Status: queued
```
