from django import forms
from .models import FoodUsage

class FoodUsageForm(forms.ModelForm):
    class Meta:
        model = FoodUsage
        fields = ["food_item", "quantity"]
