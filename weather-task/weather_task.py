import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

cities = ["Sofia", "Melbourne", "Tokyo", "Los Angeles", "Cape Town"]

weather_data = []

for city in cities:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()
    weather_data.append({
        "city": city,
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"]
    })

# Print weather info
for wd in weather_data:
    print(f"{wd['city']}: {wd['weather']}, Temp: {wd['temp']}°C, Humidity: {wd['humidity']}%")

# Additional statistics
coldest = min(weather_data, key=lambda x: x["temp"])
avg_temp = sum([x["temp"] for x in weather_data]) / len(weather_data)
print(f"\nColdest city: {coldest['city']}")
print(f"Average temperature: {avg_temp:.2f}°C")
