from django.urls import path
from . import views

urlpatterns = [
    path('', views.hr_request_page, name='hr_requests'),
]
