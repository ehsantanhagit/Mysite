from django.shortcuts import render
from django.http import HttpResponse

def index_viewe(request):
    return render(request,'website/index.html')

def about_viewe(request):
    return render(request,'website/about.html')

def contact_viewe(request):
    return render(request,'website/contact.html')

def test_viewe(request):
    return render(request,'website/test.html')