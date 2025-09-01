import tkinter as tk
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather():
    city = city_entry.get()
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        result_label.config(text=f"{city}: {data['weather'][0]['description']}, "
                                 f"Temp: {data['main']['temp']}°C, "
                                 f"Humidity: {data['main']['humidity']}%")
    else:
        result_label.config(text="City not found!")

root = tk.Tk()
root.title("Weather App")

tk.Label(root, text="Enter city name:").pack()
city_entry = tk.Entry(root)
city_entry.pack()

tk.Button(root, text="Get Weather", command=get_weather).pack()
result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
