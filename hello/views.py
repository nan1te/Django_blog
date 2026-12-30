from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello Nanite! ")
def contacts(request):
    return HttpResponse("Contacts: nanite!")
def about(request):
    return HttpResponse("Parlament member, dancer, coder, excellent student, 7.0 ielts, learning french, history master")