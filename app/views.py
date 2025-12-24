from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def chandana(request):
    return HttpResponse("chandana is innocent")
def ballaya(request):
    return HttpResponse('<span style='color:red;'><marquee><h1>Jai Ballaya</h1></marquee></span>')