from fastapi import FastAPI,Query,HTTPException
import os
from dotenv import load_dotenv
import requests

load_dotenv()

app=FastAPI()

key=os.getenv("API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.get("/get-weather")

def get_weather(
    city: str = Query(..., description="City name"),
    units: str = Query("metric", description="Units: metric or imperial")
):
    params = {
    "q": city,
    "appid": key,
    "units": units
}

    response=requests.get(BASE_URL,params=params)
    data=response.json()

    if response.status_code!=200:
        raise HTTPException(status_code=response.status_code,detail=data.get("message", "Error"))
    return{
        "city": city,
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
    }