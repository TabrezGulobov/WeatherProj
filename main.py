import requests
from dotenv import  load_dotenv
import os

load_dotenv()

class WeatherData:
    def __init__(self, city_name, temperature, description):
        self.city_name = city_name
        self.temperature = temperature
        self.description = description

    def __str__(self):
        return f"{self.city_name}: {self.temperature}°C, {self.description}"


class Client:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, city, city_ru_name):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            "lang": "ru"
        }
    
        response = requests.get(self.base_url, params=params)

        if response.status_code != 200:
            return None

        data = response.json()

        weather = WeatherData(
            city_name=city_ru_name,
            temperature=data["main"]["temp"],
            description=data["weather"][0]["description"]
        )

        return weather


class WeatherApp:
    def __init__(self, weather_client):
        self.client = weather_client
        self.cities = {
            "Dushanbe": "Душанбе",
            "Moscow": "Москва",
            "Mumbai": "Мумбай",
            "New York": "Нью-Йорк",
            "Tokyo": "Токио"
        }

    def show_weather(self):   
        print("Погода в городах:\n")

        for city_en, city_ru in self.cities.items():
            weather_data = self.client.get_weather(city_en, city_ru)

            if weather_data:
                print(weather_data)
            else:
                print(f"{city_ru}: ошибка получения данных")


api_key = os.getenv("API_KEY")

client = Client(api_key)
app = WeatherApp(client)
app.show_weather()
