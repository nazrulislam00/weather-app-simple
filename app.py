import requests

API_KEY = "YOUR_API_KEY"
CITY = "London"
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def get_weather():
    response = requests.get(URL)
    data = response.json()

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    print(f"City: {CITY}")
    print(f"Temperature: {temp} °C")
    print(f"Condition: {desc}")

if __name__ == "__main__":
    get_weather()
