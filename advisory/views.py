from django.shortcuts import render, redirect
from django.views import View
from .forms import OutdoorActivityForm, RegistrationForm
from advisory.services.weather import get_coordinates, get_weather
from .models import WeatherSnapshot, HeatSafetyAdvice
from advisory.services.advice import prepare_advice_input, generate_advice
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin

def home(request):
    return render(request, "home.html")

def activity_form(request):
    return render(request, "activity_form.html")

class ActivityFormView(LoginRequiredMixin, View):
    
    # def get(self, request):
    #     return render(request, "activity_form.html")
    
    def get(self, request):
        form = OutdoorActivityForm()
        return render(
            request, 
            "activity_form.html",
            {'form': form}
        )
    
    def post(self, request):
        form = OutdoorActivityForm(request.POST)
        
        if form.is_valid():
            
            city = form.cleaned_data["location"]
            coordinates = get_coordinates(city)

            if coordinates is None:
                form.add_error("location", "Could not find this city or retrieve its location.")
                return render(
                    request,
                    "activity_form.html",
                    {"form": form}
                )
                
            latitude, longitude, timezone = coordinates
            planned_date = form.cleaned_data["planned_date"]
            planned_time = form.cleaned_data["planned_time"]
            target_time = f"{planned_date}T{planned_time.strftime('%H:%M')}"
            
            weather = get_weather(
                latitude,
                longitude,
                target_time,
                timezone
            )

            if weather is None:
                form.add_error(
                    None,
                    "Weather data is unavailable for the selected date and time. Please try another time."
                )
                return render(
                    request,
                    "activity_form.html",
                    {"form": form}
                )
            
            # activity = form.save()
            activity = form.save(commit=False)
            activity.user = request.user
            activity.save()
            form.save_m2m()

            weather_snapshot = WeatherSnapshot.objects.create(
                activity=activity,
                temperature=weather["temperature"],
                humidity=weather["humidity"],
                feels_like=weather["feels_like"],
                wind_speed=weather["wind_speed"],
                uv_index=weather["uv_index"]
            )
            
            advice_input = prepare_advice_input(
                activity,
                weather_snapshot
            )

            advice_data = generate_advice(advice_input)

            HeatSafetyAdvice.objects.create(
                activity=activity,
                recommendations=advice_data
            )
                        
            return render(
                request,
                "activity_form.html",
                {
                    'form':OutdoorActivityForm(),
                    'submitted': True,
                    'activity': activity,
                    'weather': weather,
                    'advice': advice_data,
                },
            )
        print(form.errors)
        return render(
            request,
            "activity_form.html",
            {'form':form}
        )
        
        
def register(request):

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("home")

    else:
        form = RegistrationForm()

    return render(
        request,
        "register.html",
        {"form": form}
    )