from django.urls import path,include
from django.contrib import admin
from myapp import views


urlpatterns = [
    

    path('login_view',views.login_view, name='login_view'),
    path('logout_view',views.logout_view,name='logout_view'),
    path('',views.home,name='home'),
]
