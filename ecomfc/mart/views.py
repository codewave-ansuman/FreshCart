from django.shortcuts import render

# Create your views here.


def mart(request):
    return render(request,'mart.html')