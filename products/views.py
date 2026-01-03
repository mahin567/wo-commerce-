from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Product, Category
from .cart import Cart


def product_list(request):
    products = Product.objects.filter(available=True)
    return render(request, 'products/product_list.html', {'products': products})


from django.shortcuts import render, get_object_or_404
from .models import Product

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    related_products = Product.objects.exclude(id=product.id).filter(available=True)[:4]

    # Your hide rating logic (this can come from settings, user preference, product field, etc.)
    hide_rating = False # ← Change to False when you want to show ratings/reviews

    # You can make it dynamic, e.g.:
    # hide_rating = product.hide_rating  # if you add a BooleanField to Product model
    # or
    # hide_rating = request.user.profile.hide_ratings if request.user.is_authenticated else True

    context = {
        'product': product,
        'related_products': related_products,
        'hide_rating': hide_rating,          # ← This is the key flag
    }

    return render(request, 'products/product_detail.html', context)

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'products/cart_detail.html', {'cart': cart})


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity_change = int(request.POST.get('quantity', 1))
        
        product_id_str = str(product.id)
        current_item = cart.cart.get(product_id_str, {'quantity': 0, 'price': str(product.price)})
        current_qty = current_item['quantity']
        new_qty = current_qty + quantity_change
        
        if new_qty <= 0:
            cart.remove(product)
            messages.success(request, f'{product.name} removed from cart.')
        else:
            cart.cart[product_id_str] = {
                'quantity': new_qty,
                'price': str(product.price)
            }
            cart.save()
            messages.success(request, 'Cart updated successfully!')
    
    return redirect('cart_detail')


def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        cart.remove(product)
        messages.success(request, f'{product.name} removed from cart.')
    
    return redirect('cart_detail')


def dashboard(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    total_products = products.count()
    return render(request, 'products/dashboard.html', {
        'products': products,
        'categories': categories,
        'total_products': total_products,
    })


def ajax_search(request):
    query = request.GET.get('q', '').strip()
    results = []

    if len(query) >= 2:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(overview__icontains=query) |
            Q(category__name__icontains=query)
        ).filter(available=True)[:10]  # removed distinct() to avoid potential error

        for product in products:
            short_overview = product.overview or (product.description[:120] + '...' if product.description else 'No description available')
            results.append({
                'name': product.name,
                'category': product.category.name if product.category else 'Uncategorized',
                'overview': short_overview,
                'image': product.image.url if product.image else 'https://via.placeholder.com/60?text=Img',
                'url': product.get_absolute_url(),
            })

    # Always return this structure
    return JsonResponse({'results': results})

    
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, available=True)
    return render(request, 'products/category_detail.html', {'category': category, 'products': products})