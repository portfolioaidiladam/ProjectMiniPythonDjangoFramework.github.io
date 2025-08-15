from django.shortcuts import render, get_object_or_404
from .models import Menu

def index(request):
    return render(request, 'index.html')

def menu(request):
    menu_items = Menu.objects.all().order_by('name')  # Alphabetical order
    context = {
        'menu_items': menu_items
    }
    return render(request, 'menu.html', context)

def menu_item(request, pk):
    item = get_object_or_404(Menu, pk=pk)
    context = {
        'item': item
    }
    return render(request, 'menu_item.html', context)

def about(request):
    return render(request, 'about.html')

def book(request):
    return render(request, 'book.html')