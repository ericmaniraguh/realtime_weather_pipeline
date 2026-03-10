# import os
# import requests
# from pathlib import Path
# from dotenv import load_dotenv


# # dynamic path to .env
# load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

# def get_current_weather(city):
#     api_key = os.getenv("WEATHERSTACK_API_KEY")
#     if not api_key:
#         raise ValueError(".env file missing or API key not set.")
    
#     base_url = "http://api.weatherstack.com/current"
#     params = {"access_key": api_key, "query": city, "units": "m"}
    
#     response = requests.get(base_url, params=params)
#     if response.status_code == 200:
#         return response.json()
#     else:
#         raise Exception(f"API request failed: {response.status_code}")

# if __name__ == "__main__":
#     city = "New York"
#     weather = get_current_weather(city)
#     print(weather)


import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load .env dynamically from project root
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

def get_current_weather(city):
    api_key = os.getenv("WEATHERSTACK_API_KEY")
    if not api_key:
        raise ValueError(".env file missing or API key not set.")

    base_url = "http://api.weatherstack.com/current"
    params = {"access_key": api_key, "query": city, "units": "m"}

    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API request failed: {response.status_code}")