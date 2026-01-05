from django.urls import path
from . import views

urlpatterns = [
    path('', views.organization_page, name='organization'),
]
