from django.contrib import admin
from django.urls import path,include
from .views import *
urlpatterns = [
   path('',register_view,name='register'),
   path('login/',login_view,name='login'),
   path('Requets/',Request_view,name='request'),
   path('my_requests/',my_requests,name='my_requests'),
   path('queue_list/',queue_list,name='queue_list'),
   path('notifications/',notifications,name='notifications'),
   path('create_request/',create_request,name='create_request  '),
]
