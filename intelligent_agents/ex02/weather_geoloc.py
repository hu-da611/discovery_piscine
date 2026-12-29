#!/usr/bin/env python
"""Ask for a location name and display the current weather there."""

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"


def find_location(name):
    """Return the first place matching the name, or None."""
    params = {"name": name, "count": 1}
    response = requests.get(GEO_URL, params=params, timeout=10)
    response.raise_for_status()
    results = response.json().get("results")
    return results[0] if results else None


def get_weather(latitude, longitude):
    """Return the current weather as a dictionary."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,"
                   "cloud_cover,wind_speed_10m",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]


def display_weather(city, weather):
    """Print the weather in the format of the subject."""
    lines = [
        f"- temperature(C): {round(weather['temperature_2m'])}",
        f"- humidity: {round(weather['relative_humidity_2m'])}%",
        f"- cloud: {round(weather['cloud_cover'])}%",
        f"- wind: {round(weather['wind_speed_10m'])}km/h",
    ]
    print(f"The current weather in {city} is:")
    print("\n".join(lines))


def main():
    try:
        name = input("Location?: ").strip()
        if not name:
            print("Error: the location cannot be empty.")
            return
        place = find_location(name)
        if place is None:
            print(f"Error: location '{name}' was not found.")
            return
        weather = get_weather(place["latitude"], place["longitude"])
        display_weather(place["name"], weather)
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
