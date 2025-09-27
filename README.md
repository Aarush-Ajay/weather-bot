# Weather Bot in Python

## Project Overview

This project is a simple, command-line based Weather Bot built with Python. It leverages the OpenWeatherMap API to fetch and display real-time weather data for any city in the world. The application is designed to be interactive and user-friendly, providing a clean summary of current weather conditions directly in the terminal.

## Features

- **Real-Time Weather Data**: Fetches up-to-the-minute weather information.
- **Global Coverage**: Get weather for any city by simply typing its name.
- **Key Weather Metrics**: Displays essential data including temperature (°C), humidity (%), and a description of current conditions (e.g., "Clear sky", "Light rain").
- **Interactive Interface**: A simple loop prompts the user for input, allowing them to check multiple cities in one session.

## Technical Implementation

- **Language**: Python 3
- **Core Libraries**:
  - `requests`: For making HTTP requests to the OpenWeatherMap API.
  - `os`: Used to securely access the API key from an environment variable.
- **API**: This project uses the free tier of the [OpenWeatherMap Current Weather Data API](https://openweathermap.org/current).

## How to Run

1.  **Prerequisites**: Ensure you have Python 3 and the `requests` library installed.
2.  **API Key**: You will need a free API key from [OpenWeatherMap](https://openweathermap.org/appid).
3.  **Set Environment Variable**: For security, set your API key as an environment variable.
    * **Windows**: `set OWM_API_KEY="YOUR_API_KEY_HERE"`
    * **macOS/Linux**: `export OWM_API_KEY="YOUR_API_KEY_HERE"`
4.  **Execute**: Run the script from your terminal: `python weather_bot.py`
