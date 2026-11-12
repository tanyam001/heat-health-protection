import requests

def get_coordinates(city):
    
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }
    
    # geo_response = requests.get(geocoding_url, params)
    
    # geo_data = geo_response.json()
    try:
        geo_response = requests.get(
            geocoding_url,
            params=params,
            timeout=10
        )

        geo_response.raise_for_status()

        geo_data = geo_response.json()

    except requests.RequestException:
        return None
    
    # if "results" not in geo_data:
    #     return None
    if not geo_data.get("results"):
        return None

    location_data = geo_data["results"][0]

    latitude = location_data["latitude"]
    longitude = location_data["longitude"]
    timezone = location_data["timezone"]
    
    return latitude, longitude, timezone

def get_weather(latitude, longitude, target_time, timezone):

    weather_url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "uv_index"
        ],
        "forecast_days": 7,
        "timezone": timezone
    }

    # response = requests.get(weather_url, params=params)

    # weather_data = response.json()
    # hourly_weather = weather_data["hourly"]
    
    try:
        response = requests.get(
            weather_url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        weather_data = response.json()
        
        if "hourly" not in weather_data:
            return None
        
        hourly_weather = weather_data["hourly"]

    except requests.RequestException:
        return None

    times = hourly_weather["time"]

    # if target_time not in times:
    #     return None

    # index = times.index(target_time)
    
    matching_times = [
        time for time in times
        if time <= target_time
    ]
    
    if not matching_times:
        return None
    
    selectd_time = matching_times[-1]
    index = times.index(selectd_time)

    return {
        "temperature": hourly_weather["temperature_2m"][index],
        "humidity": hourly_weather["relative_humidity_2m"][index],
        "feels_like": hourly_weather["apparent_temperature"][index],
        "wind_speed": hourly_weather["wind_speed_10m"][index],
        "uv_index": hourly_weather["uv_index"][index]
    }