from django.contrib import admin
from django.urls import path
from api.views import add_numbers

urlpatterns = [
    path('add/<int:a>/<int:b>/', add_numbers),  # example: /add/10/20/
]
