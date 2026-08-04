import requests
from datetime import datetime


# API URL
API_URL = "https://official-joke-api.appspot.com/random_joke"


def fetch_joke():
    """
    Fetch a random joke from the public API.
    """

    try:
        response = requests.get(API_URL, timeout=10)

        # Raise an exception if the API returns an error status
        response.raise_for_status()

        # Convert JSON response into a Python dictionary
        data = response.json()

        return data

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return None

    except requests.exceptions.Timeout:
        print("Error: The API request timed out.")
        return None

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def display_joke(data):
    """
    Display the retrieved joke in the terminal.
    """

    print("\n===================================")
    print("       DAILY DIGEST")
    print("===================================")

    print("API Name: Official Joke API")
    print("Date:", datetime.now().strftime("%Y-%m-%d"))

    print("\nJoke:")
    print(data["setup"])
    print(data["punchline"])

    print("===================================")


def save_report(data):
    """
    Save the API information in daily_report.txt.
    """

    current_date = datetime.now().strftime("%Y-%m-%d")

    report = f"""
===================================
        DAILY DIGEST REPORT
===================================

Date:
{current_date}

API Name:
Official Joke API

Retrieved Information:

Setup:
{data["setup"]}

Punchline:
{data["punchline"]}

===================================
"""

    try:
        with open("daily_report.txt", "w") as file:
            file.write(report)

        print("\nReport saved successfully as daily_report.txt")

    except OSError as error:
        print("Error while saving report:", error)


def main():
    """
    Main function of the Daily Digest CLI.
    """

    print("Fetching daily information...")

    data = fetch_joke()

    if data is not None:

        display_joke(data)

        save_report(data)

    else:
        print("Unable to retrieve daily information.")


# Start the program
main()