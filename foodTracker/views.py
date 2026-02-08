import calendar
from datetime import date
from django.shortcuts import get_object_or_404, redirect, render
from .forms import FoodUsageForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from .models import FoodUsage
from django.db.models import F, Sum, ExpressionWrapper, DecimalField


def employeeEntry(request):
    # Sends the item_used and the quantity to the database when the form is submitted
    if request.method == "POST":
        form = FoodUsageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("employee")
    else:
        form = FoodUsageForm()

    # Retrieve all food usage records
    food_usage = FoodUsage.objects.filter(date_used=date.today())

    return render(request, "employee/employee_entry.html", {
        "form": form,
        'food_usage': food_usage
    })

# Decorator to check if user is in a specific group
# This is used to restrict access to certain views based on user roles (e.g., Admin, Employee)
# The decorator checks if the user is authenticated and belongs to the specified group before allowing access to the view.
# If the user is not authenticated or does not belong to the required group, they are redirected to the login page.
def group_required(group_name):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')

            if not request.user.groups.filter(name=group_name).exists():
                return redirect('login')

            return view_func(request, *args, **kwargs)

        return _wrapped_view
    return decorator


@login_required
@group_required("Admin")
def AdminDashboard(request):
    # Retrieves all food usage records for the current month and year to display on the admin dashboard.
    monthly_food_usage = FoodUsage.objects.filter(date_used__year=date.today().year,
    date_used__month=date.today().month)

    # Converts month number to month name
    month = date.today().month
    month_name = calendar.month_name[month]
    

    return render(request, 'admin_dashboard/admin_home.html', {
        'monthly_food_usage': monthly_food_usage,
        'month_name': month_name,
    })

def login_view(request):
    # If the user is already logged in, redirect them
    if request.user.is_authenticated:
        return dashboard_redirect(request)

    error_message = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            # Redirect based on role
            return dashboard_redirect(request)  
        else:
            error_message = "Invalid username or password"

    return render(request, 'login.html', {'error': error_message})

def logout_view(request):
    logout(request)

    return redirect('login')
    

@login_required
def dashboard_redirect(request):
    user = request.user

    # Admin/Manager roles 
    if user.is_superuser or user.groups.filter(name="Admin").exists():
        return redirect('admin_dashboard') 

    # Employee role
    if user.groups.filter(name="Employee").exists():
        return redirect('employee')

    
    logout(request)
    return redirect('login') 


@login_required
@group_required("Admin")
def admin_add_item(request):
    # Sends the item_used and the quantity to the database when the form is submitted
    if request.method == "POST":
        form = FoodUsageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_dashboard")
    else:
        form = FoodUsageForm()


    return render(request, "admin_dashboard/add_item.html", {
        "form": form,
    })

@login_required
@group_required("Admin")
def generate_report(request):
    # Retrieves all food usage records for the current month and year to display on the admin dashboard.
    monthly_food_usage = FoodUsage.objects.filter(date_used__year=date.today().year,
    date_used__month=date.today().month)

    # Converts month number to month name
    month = date.today().month
    month_name = calendar.month_name[month]

    # Calculates total cost
    # Query to calculate total cost for each food usage record by multiplying the quantity used with the cost per unit of the food item.
    items_with_cost = FoodUsage.objects.annotate(
    total_cost=ExpressionWrapper(
        F('quantity') * F('food_item__cost_per'),
        output_field=DecimalField(max_digits=12, decimal_places=2))
)
    #  Debugging print used to aid in explaining function
    print("Total spent:", items_with_cost.values_list('total_cost', flat=True))

    # Aggregates the total cost for all food usage records in the current month by summing the total_cost field calculated in the 
    # previous step. The result is stored in the total_spent variable.
    total_spent = items_with_cost.aggregate(Sum('total_cost'))['total_cost__sum']
    

    return render(request, 'admin_dashboard/admin_report.html', {
        'food_usage': monthly_food_usage,
        'total': total_spent,
        'month_name': month_name,
    })


def edit_item(request, item_id):
    food_usage = get_object_or_404(FoodUsage, pk=item_id)

    # Updates the item_used and the quantity in the database when the form is submitted
    if request.method == 'POST':
        form = FoodUsageForm(request.POST, instance=food_usage)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = FoodUsageForm(instance=food_usage)

    return render(request, 'admin_dashboard/edit_item.html', {
        'form': form,
        'food_usage': food_usage
    })