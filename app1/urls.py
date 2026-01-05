from django.urls import path
from .views import *

urlpatterns = [
    path("/dashboard", home, name="home"),
    path("second/", second, name="second"),
    path("upload/", upload_profile_pic, name="upload_profile_pic"),
]