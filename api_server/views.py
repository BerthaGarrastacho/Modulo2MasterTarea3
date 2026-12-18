from django.shortcuts import render


def home(request):
    return render(request, 'home.html')

def docs(request):
    return render(request, 'docs.html')

