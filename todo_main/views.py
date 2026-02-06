from django.http import HttpRequest,HttpResponse,Http404
from django.shortcuts import render


def home(request):
    
    return render(request,'home.html')
    