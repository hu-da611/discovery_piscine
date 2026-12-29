#!/usr/bin/env python
"""A small chatbot that answers questions about the current weather.

It uses the Groq LLM to find the city in the question. Without a key,
or if Groq fails, it falls back to a simple keyword search.
"""

import json
import os
import re

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")

KEYWORDS = ("weather", "temperature", "humidity", "cloud", "wind",
            "hot", "cold", "warm")

SYSTEM_PROMPT = (
    "You read a user's question. If it asks about the current weather of a "
    'place, answer with JSON {"city": "<place name in English>"}. '
    'Otherwise answer with JSON {"city": null}. Answer with JSON only.'
)


def city_from_llm(question, api_key):
    """Ask Groq for the city. Return None if not a weather question."""
    body = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        "response_format": {"type": "json_object"},
        "reasoning_effort": "low",
    }
    headers = {"Authorization": f"Bearer {api_key}"}
    response = requests.post(GROQ_URL, json=body, headers=headers, timeout=15)
    response.raise_for_status()
    answer = response.json()["choices"][0]["message"]["content"]
    city = json.loads(answer)["city"]
    if city is None:
        return None
    return str(city).strip() or None


def city_from_keywords(question):
    """Find the city with keywords. Return None if nothing is found."""
    text = question.lower()
    if not any(re.search(rf"\b{word}(s|y)?\b", text) for word in KEYWORDS):
        return None
    matches = re.findall(r"\b(?:in|at|for)\s+([^?!.,]+)", question,
                         re.IGNORECASE)
    if not matches:
        return None
    city = re.sub(r"\b(right now|now|today|currently|please)\b", "",
                  matches[-1], flags=re.IGNORECASE)
    return city.strip() or None


def find_city(question):
    """Use the LLM if possible, otherwise the keywords."""
    api_key = os.environ.get("GROQ_API_KEY")
    if api_key:
        try:
            return city_from_llm(question, api_key)
        except (requests.exceptions.RequestException, KeyError,
                IndexError, TypeError, ValueError):
            print("(Groq is not available, using keywords instead)")
    return city_from_keywords(question)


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


def describe_weather(city, weather):
    """Build the answer of the chatbot."""
    cloud = weather["cloud_cover"]
    if cloud < 10:
        sky = "there are no clouds in the sky"
    elif cloud < 50:
        sky = "there are a few clouds in the sky"
    else:
        sky = "there are a lot of clouds in the sky"
    return (
        f"The current weather in {city} is a temperature of "
        f"{round(weather['temperature_2m'])} degrees (C), a humidity of "
        f"{round(weather['relative_humidity_2m'])}%, {sky} and a wind of "
        f"{round(weather['wind_speed_10m'])}km/h."
    )


def answer(question):
    """Answer one question."""
    city = find_city(question)
    if city is None:
        print("Error: please ask about the weather in a place, "
              "for example: What is the weather in Paris?")
        return
    place = find_location(city)
    if place is None:
        print(f"Error: location '{city}' was not found.")
        return
    weather = get_weather(place["latitude"], place["longitude"])
    print(describe_weather(place["name"], weather))


def main():
    print("Ask me about the weather (type 'exit' to quit).")
    while True:
        try:
            question = input("Ask?: ").strip()
            if question.lower() in ("exit", "quit"):
                break
            if question:
                answer(question)
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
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