# Telegram Weather Bot

Python + aiogram + aiohttp. Current weather and 5-day forecast via OpenWeatherMap.

## Setup
1. Python 3.10+
2. `python -m venv .venv && . .venv/bin/activate` (Windows: `.venv\Scripts\activate`)
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill `TOKEN`, `WEATHER_API_KEY`.
5. `python -m app.run`

## Commands
- /start, /help
- /weather <city>
- /forecast <city>
