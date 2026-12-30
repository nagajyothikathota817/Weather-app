
import requests

def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    current = data["current"]

    print("\nCurrent Weather Details")
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind Speed:", current["wind_speed_10m"], "km/h")


try:
    lat = float(input("Enter latitude: "))
    lon = float(input("Enter longitude: "))

    get_weather(lat, lon)

except ValueError:
    print("Please enter valid numbers!")

except requests.exceptions.RequestException:
    print("Internet connection problem. Please try again.")
