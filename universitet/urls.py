from django.urls import path

from .views import *

urlpatterns = [
    path('', universitet, name='universitet_page')
]
