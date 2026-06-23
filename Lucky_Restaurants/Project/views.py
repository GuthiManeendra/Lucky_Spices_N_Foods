from django.shortcuts import render
from django.http import HttpResponse
from .Forms import RegisterUser

# Create your views here.
def Home(request):
    form=RegisterUser()
    return render(request,'Home.html',{'form':form})

def index(request):
    return render(request,'index.html')

def Register(request):
    if request.method=='POST':
        form=RegisterUser(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('<h1>Registed Successfully</h1>')
    else:
        form=RegisterUser()
    return render(request,'Register.html',{'form':form})
