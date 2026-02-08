from django.contrib import admin
from .models import FoodItem, UnitType, FoodUsage

# Register your models here.
admin.site.register(FoodItem)
admin.site.register(UnitType)
admin.site.register(FoodUsage)