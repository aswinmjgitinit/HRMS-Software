from django.urls import path
from . import views

urlpatterns = [
    path('', views.payrolls_page, name='payrolls'),
]
