from django.shortcuts import render
from .models import Product


def product_list(request):
    query = request.GET.get('q', '').strip()
    products = Product.objects.filter(is_active=True).order_by('order', 'id')

    if query:
        products = products.filter(name__icontains=query)

    context = {
        'products': products,
        'query': query,
        'result_count': products.count(),
    }
    return render(request, 'products/product_list.html', context)
