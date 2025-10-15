from django.shortcuts import render

def inventory_page(request):
    return render(request, 'inventory/index.html')

def cars_page(request):
    return render(request, 'inventory/cars.html')