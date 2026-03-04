from django.contrib import admin

from .models import *

# Register your models here.

class FlightAdmin(admin.ModelAdmin):
    models= flight
    list_display = [
        'flight_company',
        'flight_name',
        'flight_no',
        'source',
        'destination',
        'price',
        'departure_time',
        'arrival_time'
    ]


admin.site.register(flight,FlightAdmin)