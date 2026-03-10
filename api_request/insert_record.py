from api_request import get_current_weather
import time

cities = ["New York", "London", "Tokyo"]

for city in cities:
    try:
        weather_data = get_current_weather(city)
        location = weather_data.get("location", {})
        current = weather_data.get("current", {})
        
        print(f"City: {location.get('name')}, Country: {location.get('country')}")
        print(f"Temperature: {current.get('temperature')}°C")
        print(f"Weather: {current.get('weather_descriptions')}")
        print("-" * 40)
    except Exception as e:
        print(f"Error fetching weather for {city}: {e}")
    
    time.sleep(2)  # prevent rate limiting