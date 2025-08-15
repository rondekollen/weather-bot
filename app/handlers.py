from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from app.weather_api import get_weather,  get_forecast


router = Router()

@router.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer(
        "👋 Hello! I'm your weather assistant bot.\n"
        "Type /help to see what I can do for you!"
    )


@router.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "ℹ️ Here's what I can do:\n"
        "/start - Start the bot\n"
        "/help - Show this message\n"
        "/weather <city> - Get current weather\n"
        "/forecast <city> - Get 5-day forecast"
    )
    
@router.message(Command("weather"))
async def weather_cmd(message: Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("🌍 Please provide a city name.\nExample: /weather London")
        return

    city = parts[1]
    data = await get_weather(city)

    if data is None:
        await message.answer("❌ City not found or API error.")
        return
    
    if isinstance(data, dict) and "error" in data:
        await message.answer(f"❌ {data['error']}")
        return

    name = data["name"]
    country = data["sys"]["country"]
    temp_c = round(data["main"]["temp"], 1)
    feels_c = round(data["main"]["feels_like"], 1)
    temp_f = round(temp_c * 9 / 5 + 32, 1)
    feels_f = round(feels_c * 9 / 5 + 32, 1)
    description = data["weather"][0]["description"].capitalize()
    humidity = data["main"]["humidity"]
    wind = round(data["wind"]["speed"], 1)
    wid = data["weather"][0]["id"]
    emoji = "🌈"
    
    if 200 <= wid < 300:
        emoji = "⛈"
    elif 300 <= wid < 400:
        emoji = "🌦"
    elif 500 <= wid < 600:
        emoji = "🌧"
    elif 600 <= wid < 700:
        emoji = "❄️"
    elif 700 <= wid < 800:
        emoji = "🌫"
    elif wid == 800:
        emoji = "☀️"
    elif 801 <= wid <= 804:
        emoji = "☁️"
    
    await message.answer(
        f"🌥 Weather in {name}, {country}:\n"
        f"🌡 Temperature: {temp_c}°C / {temp_f}°F (feels {feels_c}°C / {feels_f}°F)\n"
        f"{emoji} Description: {description}\n"
        f"💧 Humidity: {humidity}%\n"
        f"🌬 Wind speed: {wind} m/s"
    )


def get_daily_min_max(forecast_data):
    daily_temps = {}

    for item in forecast_data['list']:
        date = item['dt_txt'][:10] 
        temp_min = item['main']['temp_min']
        temp_max = item['main']['temp_max']

        if date not in daily_temps:
            daily_temps[date] = {
                'min': temp_min,
                'max': temp_max
            }
        else:
            if temp_min < daily_temps[date]['min']:
                daily_temps[date]['min'] = temp_min
            if temp_max > daily_temps[date]['max']:
                daily_temps[date]['max'] = temp_max

    return daily_temps

@router.message(Command("forecast"))
async def forecast_cmd(message: Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("🌍 Please provide a city name.\nExample: /forecast London")
        return

    city = parts[1]
    data = await get_forecast(city)

    if data is None:
        await message.answer("❌ City not found or API error.")
        return
    if isinstance(data, dict) and "error" in data:
        await message.answer(f"❌ {data['error']}")
        return

    name = data["city"]["name"]
    country = data["city"]["country"]

    daily_temps = get_daily_min_max(data)
    if not daily_temps:
        await message.answer("🙈 No forecast data available.")
        return

    header = f"<b>📅 5-Day forecast for {name}, {country}</b>"
    blocks = []

    dates = sorted(daily_temps.keys())
    if len(dates) > 5:
        dates = dates[:5]

    for date in dates:
        temps = daily_temps[date]
        tmin_c = round(temps['min'], 1)
        tmax_c = round(temps['max'], 1)
        tmin_f = round(tmin_c * 9 / 5 + 32, 1)
        tmax_f = round(tmax_c * 9 / 5 + 32, 1)

        first_item = None
        for item in data['list']:
            if item['dt_txt'].startswith(date):
                first_item = item
                break

        if not first_item:
            await message.answer(f"⚠️ No weather data found for {date}.")
            continue

        wid = first_item['weather'][0]['id']
        description = first_item['weather'][0]['description'].capitalize()

        emoji = "🌈"
        if 200 <= wid < 300:
            emoji = "⛈"
        elif 300 <= wid < 400:
            emoji = "🌦"
        elif 500 <= wid < 600:
            emoji = "🌧"
        elif 600 <= wid < 700:
            emoji = "❄️"
        elif 700 <= wid < 800:
            emoji = "🌫"
        elif wid == 800:
            emoji = "☀️"
        elif 801 <= wid <= 804:
            emoji = "☁️"

        block = (
            f"<b>{date}</b>\n"
            f" Min: {tmin_c}°C / {tmin_f}°F\n"
            f" Max: {tmax_c}°C / {tmax_f}°F\n"
            f" {emoji} {description}"
        )
        blocks.append(block)

    text = header + "\n\n" + "\n\n".join(blocks)
    await message.answer(text, parse_mode="HTML")





