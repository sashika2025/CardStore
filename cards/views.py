from django.shortcuts import render ,get_object_or_404
from .models import Card




def card_list(request):
    cards = Card.objects.all()  # Get all cards from database
    return render(request, "cards/shop.html", {"cards": cards})

def about(request):
    return render(request, "cards/about.html")

def product_detail(request, id):
    card = get_object_or_404(Card, id=id)  # Use Card here
    return render(request, 'cards/product_detail.html', {'card': card})
    return render(request, 'cards/product_detail.html', {'product': product})   
# Create your views here.
