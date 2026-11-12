import requests

# url = "https://api.open-meteo.com/v1/forecast"

# city = "Munich"

# geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

# params1 = {
#     "name": city,
#     "count": 1,
#     "language": "en",
#     "format": "json"
# }

# geo_response = requests.get(geocoding_url, params=params1)
# # print(geo_response.status_code)
# # print(geo_response.json())

# geo_data = geo_response.json()
# location_data = geo_data['results'][0]
# latitude = location_data['latitude']
# longitude = location_data['longitude']
# print(latitude, longitude)

def get_coordinates(city):
    
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    params = [
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    ]
    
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

    return latitude, longitude

def get_weather(latitude, longitude, target_time):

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
        "timezone": "Europe/Berlin"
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

    if target_time not in times:
        return None

    index = times.index(target_time)

    return {
        "temperature": hourly_weather["temperature_2m"][index],
        "humidity": hourly_weather["relative_humidity_2m"][index],
        "feels_like": hourly_weather["apparent_temperature"][index],
        "wind_speed": hourly_weather["wind_speed_10m"][index],
        "uv_index": hourly_weather["uv_index"][index]
    }
    
    
city = "Munich"
target_time = "2026-11-05T15:00"

coordinates = get_coordinates(city)

if coordinates is not None:

    latitude, longitude = coordinates

    weather = get_weather(latitude, longitude, target_time)

    if weather is not None:
        print("City:", city)
        print("Temperature:", weather["temperature"])
        print("Humidity:", weather["humidity"])
        print("Feels like:", weather["feels_like"])
        print("Wind speed:", weather["wind_speed"])
        print("UV index:", weather["uv_index"])

    else:
        print("Weather forecast is not available for this time.")

else:
    print("City not found.")
















# weather_url = "https://api.open-meteo.com/v1/forecast"

# params = {
#     "latitude": latitude,
#     "longitude": longitude,
#     "hourly": [
#         "temperature_2m",
#         "relative_humidity_2m",
#         "apparent_temperature",
#         "wind_speed_10m",
#         "uv_index"
#     ],
#     "forecast_days": 7, 
#     "timezone": "Europe/Berlin"
# }

# response = requests.get(weather_url, params = params)
# # print(response.status_code)
# # print(response.json)
# print(response.status_code)

# weather_data = response.json()
# hourly_weather = weather_data["hourly"]

# times = hourly_weather["time"]
# temperatures = hourly_weather["temperature_2m"]
# humidity = hourly_weather["relative_humidity_2m"]
# apparent_temperatures = hourly_weather["apparent_temperature"]
# wind_speeds = hourly_weather["wind_speed_10m"]
# uv_indices = hourly_weather["uv_index"]


# print("City:", city)
# print("First forecast time:", times[0])
# print("Temperature:", temperatures[0])
# print("Humidity:", humidity[0])

# target_time = "2026-11-03T15:00"


# def get_weather(target_time):
    
#     if target_time in times:
#         index = times.index(target_time)
#         # print(index)
#         return {
#             "temperature": temperatures[index],
#             "humidity": humidity[index],
#             "feels_like": apparent_temperatures[index],
#             "wind_speed": wind_speeds[index],
#             "uv_index": uv_indices[index]
            
#         }
    
#     else:
#         return None
        
# weather = get_weather("2026-11-03T15:00")
# # print(weather)

# if weather is not None:
#     print("Temperature:", weather["temperature"])
#     print("Humidity:", weather["humidity"])
#     print("Feels like:", weather["feels_like"])
#     print("Wind speed:", weather["wind_speed"])
#     print("UV index:", weather["uv_index"])

# else:
#     print("Weather data is not available.")