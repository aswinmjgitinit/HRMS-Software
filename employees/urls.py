from django.urls import path
from . import views

urlpatterns = [
    path('', views.employees_page, name='employees'),
    path('add/', views.add_employee, name='add_employee'),
    path('<str:employee_id>/edit/', views.edit_employee, name='edit_employee'),
    path('archived/', views.archived_employees, name='archived_employees'),
]
