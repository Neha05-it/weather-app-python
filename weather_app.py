import requests
# API Key (yahan apni key paste karo)-*6)*-
API_KEY = "YOUR_API_KEY"

#User se city input
city = input("Enter city name: ")

#API URL
url = f"https://api.openweathermap.org/data/2.4/weather?q{city}&appid={API_KEY}&units=metric"

# Request bhejna 
response = requests.get(url)

#Agar city sahi hai
if response.status_code == 200:
    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n🌤 Weather Information 🌤")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Humidity:", humidity, "%")
    print("Weather:", weather)
    print("Wind Speed:", wind_speed, "m/s")

else:
    print("❌ City not found. Please enter a valid city name.")
