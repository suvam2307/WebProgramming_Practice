from django.urls import path
from . import views

urlpatterns=[
    path("",views.index,name="index"),
    path("suvam",views.suvam,name='suvam'),
    path("<str:name>",views.greet,name="greet")
]