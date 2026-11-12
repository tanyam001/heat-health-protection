import os
import requests
import json

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def prepare_advice_input(activity, weather):

    advice_input = {
        "location": activity.location,
        "planned_date": str(activity.planned_date),
        "planned_time": str(activity.planned_time),

        "activity": activity.get_activity_type_display(),
        "duration": activity.get_expected_duration_display(),
        "age_group": activity.get_age_group_display(),

        "shade_access": activity.get_shade_access_display(),
        "water_access": activity.get_water_access_display(),

        "health_disclosure": activity.get_health_disclosure_display(),

        "health_conditions": [
            condition.name
            for condition in activity.health_conditions.all()
        ],

        "medications": [
            medication.name
            for medication in activity.medications.all()
        ],

        "weather": {
            "temperature": weather.temperature,
            "humidity": weather.humidity,
            "feels_like": weather.feels_like,
            "wind_speed": weather.wind_speed,
            "uv_index": weather.uv_index
        }
    }

    return advice_input

def generate_advice(advice_input):
    
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not configured.")
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "openai/gpt-oss-120b",

        "messages": [
            {
                "role": "system",
                "content": """
                You are a heat-safety advisory assistant.

                Your task is to provide personalized heat-safety
                recommendations based on the user's planned outdoor
                activity, personal information, and weather conditions.

                Follow these principles:
                - Prioritize user safety.
                - Give clear and practical recommendations.
                - Consider the user's age, activity, duration,
                health conditions, and medications.
                - Do not diagnose medical conditions.
                - Do not recommend changing or stopping medications.
                - Do not prescribe specific fluid amounts.
                - Do not claim that an activity is completely safe.
                - If information is insufficient, acknowledge it.
                - Do not invent weather information or medical facts.
                - Distinguish general precautions from urgent warning signs.

                Return your response as valid JSON with exactly
                these five keys:

                {
                    "overall_assessment": "General assessment of the situation",
                    "before_activity": "Precautions before starting",
                    "during_activity": "Recommendations during the activity",
                    "modify_or_postpone": "When to modify, postpone, or avoid the activity",
                    "warning_signs": "Warning signs and when to seek medical help"
                }

                Each value must be a string.
                Do not include Markdown code fences or additional text
                outside the JSON object.
                """
                },
            {
                "role": "user",
                "content": str(advice_input)
            }
        ],

        "temperature": 0.3,
        "max_tokens": 1500
    }
    
    try:
        response = requests.post(
            GROQ_API_URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

    except requests.RequestException as error:
        raise RuntimeError(f"Groq API request failed: {error}")
    
    response_data = response.json()
    
    advice_text = response_data["choices"][0]["message"]["content"]
    
    try:
        advice = json.loads(advice_text)

    except json.JSONDecodeError:
        raise ValueError("Groq returned an invalid JSON response.")

    return advice