import requests

API_URL = "https://wttr.in/{}?format=j1"

def get_weather(city):
    try:
        response = requests.get(API_URL.format(city), timeout=5)
        if response.status_code != 200:
            print("City not found or service unavailable.")
            return
        data = response.json()
    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return
    current = data["current_condition"][0]
    area = data["nearest_area"][0]
    city_name = area["areaName"][0]["value"]
    country = area["country"][0]["value"]
    temp_c = current["temp_C"]
    temp_f = current["temp_F"]
    feels_like_c = current["FeelsLikeC"]
    humidity = current["humidity"]
    wind_kmph = current["windspeedKmph"]
    description = current["weatherDesc"][0]["value"]

    print(f"\n Weather in {city_name}, {country}")
    print(f" Condition : {description}")
    print(f" Temperature : {temp_c}°C / {temp_f}°F")
    print(f" Feels like : {feels_like_c}°C")
    print(f" Humidity : {humidity}%")
    print(f" Wind Speed : {wind_kmph} km/h")

def main():
    print("=== Weather CLI ===")
    while True:
        city = input("\nEnter city name (or 'quit' to exit):").strip()
        if city.lower() == "quit":
            print("Goodbye!")
            break
        if not city:
            print("Please enter a city name.")
            continue
        get_weather(city)

if __name__ == "__main__":
    main()