from django.shortcuts import render


def index(request):
    return render(request, "learners/index.html")


def login(request):
    return render(request, "learners/login.html")


def register(request):
    return render(request, "learners/register.html")