from django import forms
from .models import OutdoorActivity, HealthCondition, MedicationCategory
from django.contrib.auth.forms import UserCreationForm


class OutdoorActivityForm(forms.ModelForm):
    
    health_conditions = forms.ModelMultipleChoiceField(
        queryset = HealthCondition.objects.all(),
        required = False,
        widget = forms.CheckboxSelectMultiple
    )
    
    medications = forms.ModelMultipleChoiceField(
        queryset = MedicationCategory.objects.all(),
        required = False,
        widget = forms.CheckboxSelectMultiple
    )
    
    health_disclosure = forms.ChoiceField(
        choices = [
            #("", "Select an option"),
            ("none", "None of these"),
            ("prefer_not", "Prefer not to say")
        ],
        required = False,
        widget = forms.RadioSelect
    )
    
    class Meta:
        model = OutdoorActivity
        fields = [
            "location",
            "planned_date",
            "planned_time",
            "activity_type",
            "expected_duration",
            "age_group",
            "shade_access",
            "water_access",
            "health_conditions",
            "medications",
            "health_disclosure"
        ]
        widgets = {
            "planned_date": forms.DateInput(
                attrs = {'type':'date'}
            ),
            "planned_time": forms.TimeInput(
                attrs = {'type':'time'}
            )
        }
        
    def clean(self):
        cleaned_data = super().clean()
        
        health_conditions = cleaned_data.get("health_conditions")
        health_disclosure = cleaned_data.get("health_disclosure")
            
        if health_conditions and health_disclosure in ["none", "prefer_not"]:
            self.add_error(
                "health_disclosure",
                "You selected specific health conditions"
                "Please remove them or choose a different disclosure option."
            )
            
        elif health_conditions:
            cleaned_data["health_disclosure"] = "answered"
        
        return cleaned_data
    
    
class RegistrationForm(UserCreationForm):
    pass
