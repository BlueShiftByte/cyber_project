from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("MAIN");

def testpage(request):
    return HttpResponse("TESTINGLOL");