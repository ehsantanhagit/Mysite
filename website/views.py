from django.shortcuts import render
from django.http import HttpResponse

def index_viewe(request):
    return render(request,'index.html')

def about_viewe(request):
    return render(request,'about.html')

def contact_viewe(request):
    return render(request,'contact.html')

def test_viewe(request):

    return render(request,'test.html')