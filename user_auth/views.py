from django.shortcuts import render,redirect
from django.contrib.auth.models import User

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login_')
def profile(request):
    return render(request,'profile.html')

def login_(request):
   
    if request.method =='POST':
        username=request.POST['username']
        password = request.POST['password']

        u= authenticate(username=username,password=password)

        if u:
            login(request,u)
            return redirect('home')
        else:
            return render(request,'login_.html',{'status':True})

    return render(request,'login_.html')

def register(request):
    if request.method=='POST':
        first_name= request.POST['first_name']
        last_name= request.POST['last_name']
        email= request.POST['email']
        username= request.POST['username']
        password= request.POST['password']

        try:
            a=User.objects.get(username=username)
            return render(request,'register.html',{'status':'Oops! That username is already taken. Please choose a different one.'})
        except:
        
            a= User.objects.create(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                
            )
            a.set_password(password)
            a.save()
            
            return redirect('login_')

    return render(request,'register.html')

@login_required(login_url='login_')
def logout_(request):

    logout(request)
    return redirect('login_')


def reset_pass(request):
    user=request.user
    if request.method =='POST':
        if 'oldpass' in request.POST:
            oldpass=request.POST['oldpass']
            auth_user= authenticate(username=user.username,password=oldpass)
            if auth_user:
                return render(request,'reset_pass.html',{'newpass':True})
            else:
                return render(request,'reset_pass.html',{'wrong':True})
        
        if 'newpass' in request.POST:
            newpass= request.POST['newpass']
            user.set_password(newpass)
            user.save()
           
            return redirect('profile')
    return render(request,'reset_pass.html')

def forgot_pass(request):
    if request.method =='POST':
        username=request.POST.get('username')
        try:
            u=User.objects.get(username=username)
            request.session['fp_user']=u.username
            return redirect('new_pass')
        except User.DoesNotExist:
            return render(request,'forgot_pass.html',{'error':True})

    return render(request,'forgot_pass.html')

def new_pass(request):
    username= request.session.get('fp_user')

    if username is None:
        return redirect('forgot_pass')
    user= User.objects.get(username=username)

    if request.method == 'POST':
        new_pass= request.POST.get('password')

        if user.check_password(new_pass):
            return render(request,'new_pass.html',{'error':'new password should not similar to old password'})
        
        user.set_password(new_pass)
        user.save()

        del request.session['fp_user']
        return redirect('login_')
        

    return render(request,'new_pass.html')

@login_required(login_url='login_')
def update(request,pk):
    a= User.objects.get(id=pk)
    if request.method == 'POST':
       
        first_name= request.POST['first_name']
        last_name= request.POST['last_name']
        
        email=request.POST['email']

       
        a.first_name=first_name
        a.last_name=last_name
        a.email=email
        a.save()
       
        return redirect('profile')

    return render(request,'update.html',{'data':a})