import requests
from datetime import datetime


def get_weather():
    """
    Fetch weather information from Open-Meteo API.
    """

    # Coordinates for Gujranwala
    latitude = 32.1877
    longitude = 74.1945

    api_url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,"
        f"apparent_temperature,weather_code,wind_speed_10m"
    )

    try:
        response = requests.get(api_url, timeout=10)

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return None

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return None

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def display_weather(data):
    """
    Display weather information.
    """

    current_weather = data["current"]

    print("\n===================================")
    print("       DAILY WEATHER DIGEST")
    print("===================================")

    print("API Name: Open-Meteo")
    print("Date:", datetime.now().strftime("%Y-%m-%d"))

    print("\nCurrent Weather:")
    print("Temperature:",
          current_weather["temperature_2m"], "°C")

    print("Feels Like:",
          current_weather["apparent_temperature"], "°C")

    print("Humidity:",
          current_weather["relative_humidity_2m"], "%")

    print("Wind Speed:",
          current_weather["wind_speed_10m"], "km/h")

    print("Weather Code:",
          current_weather["weather_code"])

    print("===================================")


def save_report(data):
    """
    Save weather information in daily_report.txt.
    """

    current_weather = data["current"]

    current_date = datetime.now().strftime("%Y-%m-%d")

    report = f"""
===================================
       DAILY WEATHER REPORT
===================================

Date:
{current_date}

API Name:
Open-Meteo

Retrieved Information:

Temperature:
{current_weather["temperature_2m"]} °C

Feels Like:
{current_weather["apparent_temperature"]} °C

Humidity:
{current_weather["relative_humidity_2m"]} %

Wind Speed:
{current_weather["wind_speed_10m"]} km/h

Weather Code:
{current_weather["weather_code"]}

===================================
"""

    try:

        with open("daily_report.txt", "w") as file:
            file.write(report)

        print("\nReport saved successfully!")

    except OSError as error:
        print("Error while saving report:", error)


def main():

    print("Fetching weather information...")

    data = get_weather()

    if data is not None:

        display_weather(data)

        save_report(data)

    else:

        print("Unable to retrieve weather information.")


main()