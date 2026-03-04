from django.urls import path
from .views import *

urlpatterns=[
    path('',login_,name='login_'),
    path('register',register,name='register'),
    path('logout_',logout_,name='logout_'),
    path('profile',profile,name='profile'),
    path('reset_pass',reset_pass,name='reset_pass'),
    path('forgot_pass/',forgot_pass,name='forgot_pass'),
    path('new_pass/',new_pass,name='new_pass'),
    path('update/<int:pk>',update,name='update')
]