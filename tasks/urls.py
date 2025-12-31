from django.contrib import admin
from django.urls import path,include
from .views import *
urlpatterns = [
   path('',register_view,name='register'),
   path('login/',login_view,name='login'),
   path('Requets/',Request_view,name='request'),
   path('my_requests/',Request_view,name='request'),
   path('Requets/',Request_view,name='request'),
   path('Requets/',Request_view,name='request'),
]
