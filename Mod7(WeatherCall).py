"""
Weathercall.py
Uses external library: requests
API: Open-Meteo
City: New York City
"""
import requests  # External library
def get_nyc_weather():
    """Fetch current weather for NYC"""
    # NYC coordinates: Latitude 40.7128, Longitude -74.0060
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 40.7128,
        "longitude": -74.0060,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "America/New_York"
    }
    # Map weather codes to readable text
    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        95: "Thunderstorm"
    }
    try:
        #  API Call
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        #  Parsing JSON into Python dict
        data = response.json()
        current = data.get("current", {})
        #  Basic error handling for missing data
        if not current:
            print("No weather data returned from API.")
            return
        #  Clean output (not a raw dump)
        temp = current.get("temperature_2m", "N/A")
        feels_like = current.get("apparent_temperature", "N/A")
        humidity = current.get("relative_humidity_2m", "N/A")
        precip = current.get("precipitation", "N/A")
        wind = current.get("wind_speed_10m", "N/A")
        code = current.get("weather_code", -1)
        condition = weather_codes.get(code, "Unknown")

        print("=" * 40)
        print("Current Weather - New York City")
        print("=" * 40)
        print(f"Condition:   {condition}")
        print(f"Temperature: {temp}°F (Feels like {feels_like}°F)")
        print(f"Humidity:    {humidity}%")
        print(f"Precipitation: {precip} in")
        print(f"Wind Speed:  {wind} mph")
        print(f"Time:        {current.get('time', 'N/A')}")
        print("=" * 40)

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect. Check your internet.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP error - {e}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Request failed - {e}")
    except ValueError:
        print("Error: Response was not valid JSON.")
# (Run)
if __name__ == "__main__":
    get_nyc_weather()