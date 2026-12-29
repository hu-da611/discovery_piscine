#!/usr/bin/env python
"""Ask for coordinates and display the current weather there."""

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"


def ask_coordinate(prompt, limit):
    """Ask until the user types a number between -limit and +limit."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Error: please enter a number, for example 48.866667")
            continue
        if -limit <= value <= limit:
            return value
        print(f"Error: the value must be between -{limit} and {limit}")


def get_weather(latitude, longitude):
    """Return the current weather as a dictionary."""
    params = { #احداثيات جغرافية
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,"
                   "cloud_cover,wind_speed_10m",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]


def display_weather(weather):
    """Print the weather in the format of the subject."""
    lines = [
        f"- temperature(C): {round(weather['temperature_2m'])}",
        f"- humidity: {round(weather['relative_humidity_2m'])}%",
        f"- cloud: {round(weather['cloud_cover'])}%",
        f"- wind: {round(weather['wind_speed_10m'])}km/h",
    ]
    print("The current weather for this location is:")
    print("\n".join(lines))


def main():
    try:
        latitude = ask_coordinate("Latitude?: ", 90) #خط العرض
        longitude = ask_coordinate("Longitude?: ", 180)#خط الطول
        display_weather(get_weather(latitude, longitude))
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped by the user.")
    except requests.exceptions.ConnectionError:
        print("Error: cannot connect. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: the weather service took too long to answer.")
    except requests.exceptions.RequestException as error:
        print(f"Error: the weather request failed ({error}).")
    except (KeyError, TypeError, ValueError):
        print("Error: the weather service sent an unexpected answer.")
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()