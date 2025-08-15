import aiohttp
from config import WEATHER_API_KEY

async def get_weather(city: str):
    if not WEATHER_API_KEY:
        return {"error": "API key is missing"}

    url = (
        "http://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=en"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.json()
                elif response.status == 404:
                    return {"error": "City not found"}
                elif response.status == 401:
                    return {"error": "Invalid API key"}
                elif response.status == 429:
                    return {"error": "Rate limit exceeded. Please try again later."}
                else:
                    return {"error": f"API error: {response.status}"}
    except aiohttp.ClientError:
        return {"error": "Connection error. Please try again."}

async def get_forecast(city: str):
    if not WEATHER_API_KEY:
        return {"error": "API key is missing"}

    url = (
        "http://api.openweathermap.org/data/2.5/forecast"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=en"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.json()
                elif response.status == 404:
                    return {"error": "City not found"}
                elif response.status == 401:
                    return {"error": "Invalid API key"}
                elif response.status == 429:
                    return {"error": "Rate limit exceeded. Please try again later."}
                else:
                    return {"error": f"API error: {response.status}"}
    except aiohttp.ClientError:
        return {"error": "Connection error. Please try again."}
