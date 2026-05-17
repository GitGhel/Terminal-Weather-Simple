#!/usr/bin/env python3
import requests
import argparse
import sys

def get_weather(city=None, unit='m'):
    """
    Fetches weather data from wttr.in and prints the ASCII art output.
    
    Args:
        city (str): The name of the city. If None, wttr.in uses the IP location.
        unit (str): 'm' for metric, 'u' for imperial.
    """
    # Construct the URL
    # wttr.in/[city]?[options]
    # Options:
    # m: metric (Celsius, km/h)
    # u: US/imperial (Fahrenheit, mph)
    # q: quiet (no 'follow' text)
    base_url = "https://wttr.in/"
    location = city if city else ""
    url = f"{base_url}{location}?{unit}&q"
    
    # We MUST set the User-Agent to 'curl' to get the ASCII/ANSI output
    headers = {
        "User-Agent": "curl"
    }
    
    try:
        response = requests.get(url, headers=headers)
        
        # Check if the request was successful
        if response.status_code == 200:
            # wttr.in returns ANSI colored text, which print() handles fine in most terminals
            print(response.text)
        elif response.status_code == 404:
            print(f"Error: Location '{city}' not found.")
        elif response.status_code == 429:
            print("Error: Too many requests. Please try again later.")
        else:
            print(f"Error: Could not retrieve weather (Status code: {response.status_code})")
            
    except requests.exceptions.RequestException as e:
        print(f"Error: A network error occurred: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def main():
    parser = argparse.ArgumentParser(description="A nice terminal weather app with ASCII art.")
    parser.add_argument("city", nargs="?", help="The city to check weather for (default: your location).")
    parser.add_argument("-u", "--imperial", action="store_true", help="Use imperial units (Fahrenheit).")
    
    args = parser.parse_args()
    
    unit = 'u' if args.imperial else 'm'
    
    get_weather(args.city, unit)

if __name__ == "__main__":
    main()
