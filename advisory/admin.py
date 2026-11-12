from django.contrib import admin
from .models import HealthCondition, MedicationCategory, OutdoorActivity, WeatherSnapshot, HeatSafetyAdvice

admin.site.register(OutdoorActivity)
admin.site.register(MedicationCategory)
admin.site.register(HealthCondition)
admin.site.register(WeatherSnapshot)
admin.site.register(HeatSafetyAdvice)