
from django.shortcuts import render
from .models import Product

def products(request):
    all_products = Product.objects.all()

    context = {
        'products': all_products
    }

    return render(request, 'store/products.html', context)
