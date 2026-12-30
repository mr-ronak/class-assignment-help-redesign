from django.shortcuts import render


def home(request):
    return render(request, "content/home.html")


def services(request):
    return render(request, "content/services.html")


def pricing(request):
    return render(request, "content/pricing.html")