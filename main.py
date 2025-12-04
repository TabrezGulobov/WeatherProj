import requests



class WeatherClient:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        params = {
            "q": city,              
            "appid": self.api_key,  
            "units": "metric",     
            "lang": "ru"           
        }

        response = requests.get(self.base_url, params=params)
        data = response.json()

        if response.status_code == 200:
            temp = data["main"]["temp"]              
            desc = data["weather"][0]["description"] 
            return temp, desc
        else:
            return None, None


class WeatherApp:

    def __init__(self, weather_client):
        self.weather_client = weather_client
        self.cities = {
            "Dushanbe": "Душанбе",
            "Moscow": "Москва",
            "Mumbai": "Мумбай",
            "New York": "Нью-Йорк",
            "Tokyo": "Токио"
        }

    def show_weather(self):
        print("Погода в городах:")

        for eng_city, rus_city in self.cities.items():
            temp, desc = self.weather_client.get_weather(eng_city)

            if temp is not None:
                print(f"{rus_city}: {temp}°C, {desc}")
            else:
                print(f"{rus_city}: ошибка получения погоды")



api_key = "8c506fde39834acc91dddef471571077"

client = WeatherClient(api_key)   
app = WeatherApp(client)          

app.show_weather()