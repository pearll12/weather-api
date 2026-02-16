import requests 
from dotenv import load_dotenv
import os
from pprint import pprint

load_dotenv()
api_key= os.getenv("API_KEYS")

def getlatlong():
    print("\n*** WEATHER API ORG ***\n")
    city_name = input("\nEnter city name:\n")
    url_geocoding = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=5&appid={api_key}"

    response = requests.get(url_geocoding)
    if response.status_code == 200:
        data = response.json()
        # print(response)
        lat = data[0]["lat"]
        lon = data[0]["lon"]
    else :
        print("error",response.status_code, response.text)
        return

    url_weather = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=imperial"

    responsew = requests.get(url_weather)
    if responsew.status_code==200:
        data2 = responsew.json()
        print(f"\nWeather in {data2['name']}")
        print(f"\nWeather is {data2['weather'][0]['description']}")
        print(f"\nFeels like {data2['main']['feels_like']}")
        # pprint(data2) -> to prettify the json in print

if __name__ == "__main__": 
    getlatlong()

