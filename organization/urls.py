from django.urls import path
from . import views

urlpatterns = [
    path('', views.organization_page, name='organization'),
    path('branches/add/', views.add_branch, name='add_branch'),
    path('branches/<int:branch_id>/edit/', views.edit_branch, name='edit_branch'),
    path('branches/<int:branch_id>/delete/', views.delete_branch, name='delete_branch'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/<int:department_id>/edit/', views.edit_department, name='edit_department'),
    path('positions/add/', views.add_position, name='add_position'),
    path('positions/<int:position_id>/edit/', views.edit_position, name='edit_position'),
]
