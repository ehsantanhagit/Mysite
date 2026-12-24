from django.shortcuts import render
from django.http import HttpResponse , HttpResponseRedirect
from website.models import Contact
from website.forms import NameForm ,ContactForm,NewslettrForm
from django.contrib import messages

def index_view(request):
    return render(request,'index.html')

def about_view(request):
    return render(request,'about.html')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,'your ticket submited successfully.')
            return render(request,'contact.html',{'form':form})
        else:
            print(form.errors)
            messages.add_message(request,messages.ERROR,"your ticket submited didn't successfully.")
    form = ContactForm()
    return render(request,'contact.html',{'form':form})

def newsletter_view(request):
    if request.method == 'POST':
        form = NewslettrForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/')

    else:
        return HttpResponseRedirect('/')

def test_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('done')
        else:
            return HttpResponse('not valid')

    form = ContactForm()
    form = NameForm()
    return render(request,'test.html',{'form':form})