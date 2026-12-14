def say_goodbye():
    print("Goodbye!")
    print("See you later!")

say_goodbye()

def check_weather():
    temperature = 30
    if temperature > 25:
        print("It is hot!")
    else: 
        print ("Nice weather!")

check_weather()
check_weather()

def greet(name):
    print(f"Hello, {name}!")

greet("Dave")
greet("Alice")

def get_greeting_print(name):
    print(f"Hello, {name}!")  # Just displays

get_greeting_print("Ralf")

def get_greeting_return(name):
    return f"Hello, {name}!"
# Gives back value

get_greeting_return("Ralf")

saying_hello = get_greeting_return("Ralf")
saying_hello

print(saying_hello.lower())

# Date and time
import datetime
today = datetime.date.today()
print(today)  # 2024-01-15

# Operating system
import os
current_dir = os.getcwd()
print(current_dir)

# JSON data
import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
import pandas as pd
print(current_dir)

import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url, timeout=(5, 10))
response = requests.get(url)

data = response.json()

print(data)
temperature = data['current']['temperature_2m']
print(f"Temperature in Paris: {temperature}°C")
# Output: Temperature in Paris: 20.0°C

type(data)
data.keys()
data["current"]['temperature_2m']

import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")

type(response)
type(data)


import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)