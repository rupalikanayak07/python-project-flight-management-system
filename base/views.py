from django.shortcuts import render,redirect
from django.http import  HttpResponse
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required(login_url='login_')
def home(request):
    

    if 'q' in request.GET :
        q=request.GET['q']
        data= flight.objects.filter(Q(source__icontains=q) | Q(destination__icontains=q))
        
    elif 'r' in request.GET:
        r=request.GET['r']
        data= flight.objects.filter(Q(source__icontains=q) | Q(destination__icontains=r))

    else:
        data = flight.objects.all()

    return render(request,'home.html',{'data':data})



@login_required(login_url='login_')
def book_now(request,pk):

    data = flight.objects.get(id=pk)


    if request.method =='POST':
        name= request.POST['name']
        age= request.POST['age']
        adhar_no= request.POST['adhar_no']
        seat_no= request.POST['seat_no']

        user.objects.create(
            name=name,
            age= age,
            adhar_no= adhar_no,
            seat_no=seat_no
            
        )

        b=user.objects.last()
        booking.objects.create(
            user=b,
            flight =data,
            host = request.user
            )
        
        return redirect('booking_')


    return render(request,'book_now.html',{'data':data})




@login_required(login_url='login_')
def booking_(request):

    data= booking.objects.filter(Q(host=request.user))

    return render(request,'booking_.html',{'data':data})