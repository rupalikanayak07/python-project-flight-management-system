from django.urls import path

from .views import *

urlpatterns = [
    path('',home,name='home'),
   
    
    path('book_now/<int:pk>',book_now,name='book_now'),
    
    path('booking_/',booking_,name='booking_')
]