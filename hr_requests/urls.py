from django.urls import path
from . import views

urlpatterns = [
    path('', views.hr_request_page, name='hr_requests'),
    path('<str:request_type>/<int:request_id>/approve/', views.approve_request, name='approve_request'),
    path('<str:request_type>/<int:request_id>/reject/', views.reject_request, name='reject_request'),
    path('<str:request_type>/<int:request_id>/disapprove/', views.disapprove_request, name='disapprove_request'),
]
