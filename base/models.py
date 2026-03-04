from django.db import models
import datetime
from django.contrib.auth.models import User

# Create your models here.

class user(models.Model):
    name= models.CharField(max_length=30)
    age = models.IntegerField()
    adhar_no = models.IntegerField()
    seat_no =models.IntegerField()
    

class flight(models.Model):
    flight_company =models.CharField(max_length=25)
    flight_name= models.CharField(max_length=20)
    flight_no= models.IntegerField()
    price = models.IntegerField()
    source =models.CharField(max_length=30)
    destination = models.CharField(max_length=30)
    departure_time = models.TimeField(default=datetime.time(0, 0))
    arrival_time = models.TimeField(default=datetime.time(0, 0))
    date= models.DateField()



class booking(models.Model):
    user=models.ForeignKey(user, on_delete=models.CASCADE)
    flight=models.ForeignKey(flight, on_delete=models.CASCADE)
    host = models.ForeignKey(User,on_delete=models.CASCADE)
    
   
   
