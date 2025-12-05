# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import logout




def login_view(request):
    return redirect('social:begin',backend='google-oauth2')


def logout_view(request):
    logout(request)
    return redirect('/')


def home(request):
    return render(request,'home.html')