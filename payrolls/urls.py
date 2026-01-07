from django.urls import path
from . import views

urlpatterns = [
    path('', views.payrolls_page, name='payrolls'),
    path('<int:payroll_id>/edit/', views.edit_payroll, name='edit_payroll'),
    path('<int:payroll_id>/approve/', views.approve_payroll, name='approve_payroll'),
    path('<int:payroll_id>/reject/', views.reject_payroll, name='reject_payroll'),
    path('<int:payroll_id>/disapprove/', views.disapprove_payroll, name='disapprove_payroll'),
    path('<int:payroll_id>/reconsider/', views.reconsider_payroll, name='reconsider_payroll'),
]
