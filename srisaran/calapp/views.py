from django.shortcuts import render

def calculator(request):
    return render(request, 'calapp/index.html')