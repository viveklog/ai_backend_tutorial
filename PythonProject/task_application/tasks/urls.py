from django.urls import path
from .views import my_api

urlpatterns = [
    path('api/my_api/', my_api),
]