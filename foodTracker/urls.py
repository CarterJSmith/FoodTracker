from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('employee/', views.employeeEntry, name='employee'),
    path('admin_dashboard/', views.AdminDashboard, name='admin_dashboard'),
    path('admin_dashboard/add_item/', views.admin_add_item, name='admin_add_item'),
    path('logout/', views.logout_view, name='logout'),
    path('admin_dashboard/generate_report/', views.generate_report, name='generate_report'),
    path('admin_dashboard/edit_item/<int:item_id>/', views.edit_item, name='edit_item'),
]