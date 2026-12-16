from django.urls import path,include
from . import views

urlspatterns=[
    path("",views.index,name="index")
]
