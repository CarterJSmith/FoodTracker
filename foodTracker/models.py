from django.db import models

# Create your models here.
# defines database models 

class UnitType(models.Model):
    code = models.CharField(max_length=10 ,unique=True, help_text="Short unit code (ea, cs, bag, etc.)")
    name = models.CharField(max_length=50, help_text="Human-readable unit name (Each, Case, Bag, etc.)")
    active = models.BooleanField(default=True, help_text="Whether this unit can be selected")

    def __str__(self):
        return f"{self.name} ({self.code})"


class FoodItem(models.Model):
    item_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    cost_per = models.DecimalField(max_digits=8, decimal_places=2)
    unit_type = models.ForeignKey(UnitType, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.name} ({self.item_number})"

class FoodUsage(models.Model):
    # add user to track who used the food item later
    # user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=8, decimal_places=2)
    date_used = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Used {self.quantity} of {self.food_item.name} on {self.date_used}"
