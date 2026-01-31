from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, world. You are at Home page of mysite")
    return render(request,'websites/index.html')

def about(request):
    # return HttpResponse("Hello, world. You are at about page of mysite")
    return render(request,'websites/about.html')

def contact(request):
    # return HttpResponse("Hello, world. You are at contact page of mysite")
    return render(request, 'websites/contact.html')