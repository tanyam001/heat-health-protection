from django.db import models
from django.conf import settings

class HealthCondition(models.Model):
    name = models.CharField(max_length = 100)
    def __str__(self):
        return self.name
    
class MedicationCategory(models.Model):
    name = models.CharField(max_length = 100)
    def __str__(self):
        return self.name

class OutdoorActivity(models.Model):
    
    user = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete = models.CASCADE,
            related_name = "outdoor_activities",
            null = True,
            blank = True
        )
    
    class ActivityType(models.TextChoices):
        RESTING = "resting", "Resting Outdoors"
        WALKING = "walking", "Walking"
        EXERCISE = "exercise", "Exercising Outdoors"
        PHYSICAL_LABOR = "labor", "Physical Labor Outdoors"
    
    activity_type = models.CharField(
        max_length=20,
        choices = ActivityType.choices,
    )

    location = models.CharField(max_length = 100)
    planned_date = models.DateField()
    planned_time = models.TimeField()
    
    class Duration(models.TextChoices):
        MINUTES_15 = "15_min", "15 minutes"
        MINUTES_30 = "30_min", "30 minutes"
        MINUTES_60 = "60_min", "60 minutes"
        OVER_2_HOURS = "over_2h", "more than 2 hours"
        
    class AgeGroup(models.TextChoices):
        YOUNG_ADULT = "18_39", "Young adult (18-39)"
        MIDDLE_AGED = "40_59", "Middle-aged adult (40-59)"
        OLDER_ADULT = "60_plus", "Older adult (60 and above)"
        
    expected_duration = models.CharField(
        max_length = 10,
        choices = Duration.choices
    )
    
    age_group = models.CharField(
        max_length = 10,
        choices = AgeGroup.choices
    )
    
    class AccessLevel(models.TextChoices):
        YES = "yes", "Yes"
        PARTLY = "partly", "Partly"
        NO = "no", "No"
        UNSURE = "unsure", "Unsure"
        
    class WaterAccess(models.TextChoices):
        YES = "yes", "Yes"
        NO = "no", "No"
        UNSURE = "unsure", "Unsure"
        
    shade_access = models.CharField(
        max_length = 10,
        choices = AccessLevel.choices
    )
    
    water_access = models.CharField(
        max_length = 10,
        choices = WaterAccess.choices
    )
    
    health_conditions = models.ManyToManyField(
        "HealthCondition",
        blank = True
    )
    
    medications = models.ManyToManyField(
        "MedicationCategory",
        blank = True
    )
    
    class HealthDisclosure(models.TextChoices):
        ANSWERED = "answered", "Selected health information"
        NONE = "none", "None of these"
        PREFER_NOT_TO_SAY = "prefer_not", "Prefer not to say"
        
    health_disclosure = models.CharField(
        max_length = 10,
        choices= HealthDisclosure.choices,
        blank= True
    )
    
class WeatherSnapshot(models.Model):
    
    activity = models.OneToOneField(
        OutdoorActivity,
        on_delete= models.CASCADE,
        related_name= "weather"
    )
    
    temperature = models.FloatField()
    humidity = models.FloatField()
    feels_like = models.FloatField()
    wind_speed = models.FloatField()
    uv_index = models.FloatField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
# class HealthCondition(models.Model):
#     name = models.CharField(max_length = 100)
#     def __str__(self):
#         return self.name
    
# class MedicationCategory(models.Model):
#     name = models.CharField(max_length = 100)
#     def __str__(self):
#         return self.name
    
class HeatSafetyAdvice(models.Model):

    activity = models.OneToOneField(
        OutdoorActivity,
        on_delete=models.CASCADE,
        related_name="safety_advice"
    )

    recommendations = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)