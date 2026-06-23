from django.urls import path
from . import views


urlpatterns=[
    path('home/',views.Home,name='home'),
    path('index/',views.index,name='index'),
    path('register/',views.Register,name='register')


]