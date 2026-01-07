from django.urls import path
from . import views

urlpatterns = [
    path('', views.attendance_page, name='attendance'),
    path('<str:date_str>/', views.attendance_detail, name='attendance_detail'),
]
