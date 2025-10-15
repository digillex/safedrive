from django.shortcuts import render

def home_page(request):
    return render(request, 'home/index.html')

def members_page(request):
    return render(request, 'home/members.html')