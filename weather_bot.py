import requests
import json
import os

# --- Configuration ---

# Direct Fix: Paste your API key here.
# WARNING: This is not secure for sharing on GitHub. Good for testing only.
# Please regenerate a new key on OpenWeatherMap after you are done.
API_KEY = "66795c8ee00700ef8928477305236e0a"

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# --- Core Functions ---

def get_weather(city_name):
    """Fetches and displays weather data for a given city."""
    if not API_KEY:
        # This check will now be passed since the key is hard-coded
        print("WARNING: API Key is not set.")
        print("You can get a free key from https://openweathermap.org/appid")
        return

    # Set up the parameters for the API request
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'  # Use 'imperial' for Fahrenheit
    }

    try:
        response = requests.get(BASE_URL, params=params)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status()

        weather_data = response.json()
        display_weather(weather_data)

    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 401:
            print("ERROR: Authentication failed. Please check if your API key is correct and active.")
        elif response.status_code == 404:
            print(f"ERROR: City '{city_name}' not found. Please check the spelling.")
        else:
            print(f"An HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"An error occurred connecting to the weather service: {req_err}")
    except json.JSONDecodeError:
        print("ERROR: Could not parse the server's response.")


def display_weather(data):
    """Formats and prints the weather data in a user-friendly way."""
    if data.get('cod') != 200:
        print(f"Error: {data.get('message', 'An unknown error occurred.')}")
        return

    city = data.get('name', 'N/A')
    country = data.get('sys', {}).get('country', 'N/A')
    temp = data.get('main', {}).get('temp', 'N/A')
    humidity = data.get('main', {}).get('humidity', 'N/A')
    description = data.get('weather', [{}])[0].get('description', 'N/A')

    print("\n--- Current Weather ---")
    print(f"Location:   {city}, {country}")
    print(f"Temperature: {temp}°C")
    print(f"Humidity:    {humidity}%")
    print(f"Conditions:  {description.capitalize()}")
    print("-----------------------")

# --- Main Execution ---

if __name__ == "__main__":
    print("--- Weather Bot ---")
    
    while True:
        city_input = input("Enter a city name (or type 'exit' to quit): ")
        if city_input.lower() == 'exit':
            break
        if city_input:
            get_weather(city_input)
        else:
            print("Please enter a city name.")
            
    print("Thank you for using the Weather Bot!")

