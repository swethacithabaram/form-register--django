from django.shortcuts import render
from django.shortcuts import render,redirect
from .models import *
from .models import register_form
from django.contrib import messages



# Create your views here.


def registerform(request):
    if request.method== 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password= request.POST['password']
        
        if register_form.objects.filter(username=username).exists():
           messages.error(request, "Username already exists!")
           return redirect('loginformapp:registerform')

        register_form.objects.create(
            username=username,
            email=email,
            password=password
            )
        messages.success(request, "Registration successful! Please login.")
        return redirect('loginformapp:loginform')
    return render(request, 'register.html')


def loginform(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if register_form.objects.filter(username=username, password=password).exists():
            return redirect('loginformapp:signin')  
        else:
            messages.error(request, "Invalid username or password!")
            return redirect('loginformapp:logout')  
    return render(request, 'loginform.html')

    


def signin(request):
    login=register_form.objects.all()
    return render(request,"signin.html",{'signin':login}) 


def logout(request):
    messages.success(request, "Logged out successfully!")
    return redirect('loginformapp:registerform')
