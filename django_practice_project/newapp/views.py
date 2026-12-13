from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
#Inside  the application the views.py file, we will create a function called index that will render the index.html template. The function takes a request object as an argument and returns a response object that contains the rendered template.

def index(request):
    return HttpResponse("Hello, world. You're at the newapp index.")