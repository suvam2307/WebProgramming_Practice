from django.shortcuts import render
from django.utils import timezone
from .models import Event

# Create your views here.

def index(request):
    today=timezone.now().date()
    event=Event.objects.all()
    return render(request,"newyear/index.html")
