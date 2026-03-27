from fastapi import FastAPI

app = FastAPI()

# This is our data (simulating a database)
weather_data = {
    "Nairobi": {"temp": "24°C", "condition": "Sunny"},
    "London": {"temp": "12°C", "condition": "Cloudy"},
    "New York": {"temp": "18°C", "condition": "Rainy"}
}

@app.get("/")
def home():
    return {"message": "Welcome to the Weather API! Go to /docs to test it."}

@app.get("/weather/{city}")
def get_weather(city: str):
    # Returns data for the city or a default message
    return weather_data.get(city.title(), {"error": "City not found"})

