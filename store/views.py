from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.utils import timezone
from .models import Category, Brand, Product, Offer, Order
from .cart import get_cart, add_to_cart, remove_from_cart, update_cart_quantity, cart_total


def home(request):
    """Home page with featured products and categories"""
    categories = Category.objects.filter(is_active=True)[:8]
    
    # Get one featured product from each category
    featured_products = []
    for category in categories:
        product = Product.objects.filter(
            category=category,
            is_featured=True,
            is_active=True,
            stock_quantity__gt=0
        ).first()
        if product:
            featured_products.append(product)
    
    featured_offers = Offer.objects.filter(is_featured=True, is_active=True, valid_from__lte=timezone.now(), valid_to__gte=timezone.now())[:6]
    
    context = {
        'categories': categories,
        'featured_products': featured_products,
        'featured_offers': featured_offers,
    }
    return render(request, 'store/home.html', context)


def category_products(request, category_slug):
    """Display products in a category"""
    category = get_object_or_404(Category, slug=category_slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    
    # Get active products with offers first
    featured = products.filter(
        stock_quantity__gt=0,
        offers__is_active=True,
        offers__valid_from__lte=timezone.now(),
        offers__valid_to__gte=timezone.now()
    ).distinct()[:6]
    
    context = {
        'category': category,
        'products': products,
        'featured_products': featured,
    }
    return render(request, 'store/category_products.html', context)


def product_detail(request, product_slug):
    """Display product details"""
    product = get_object_or_404(Product, slug=product_slug, is_active=True)
    
    # Get related products from same category
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]
    
    # Get active offers for this product
    active_offers = product.offers.filter(
        is_active=True,
        valid_from__lte=timezone.now(),
        valid_to__gte=timezone.now()
    )
    
    context = {
        'product': product,
        'related_products': related_products,
        'active_offers': active_offers,
    }
    return render(request, 'store/product_detail.html', context)


def cart_view(request):
    """Display shopping cart"""
    cart = get_cart(request)
    cart_items = []
    total = 0
    
    for product_id, item_data in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            quantity = item_data['quantity']
            subtotal = product.current_price * quantity
            total += subtotal
            
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal,
                'original_price': product.price,
            })
        except Product.DoesNotExist:
            continue
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'store/cart.html', context)


def add_to_cart_view(request, product_id):
    """Add product to cart"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, is_active=True)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity < 1:
            messages.error(request, 'Quantity must be at least 1')
            return redirect('store:product_detail', product_slug=product.slug)
        
        add_to_cart(request, product_id, quantity)
        messages.success(request, f'{product.name} added to cart')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'cart_count': len(get_cart(request))})
        
        return redirect('store:cart')
    return redirect('store:home')


def remove_from_cart_view(request, product_id):
    """Remove product from cart"""
    remove_from_cart(request, product_id)
    messages.success(request, 'Item removed from cart')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True})
    
    return redirect('store:cart')


def update_cart_quantity_view(request, product_id):
    """Update cart item quantity"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity < 1:
            messages.error(request, 'Quantity must be at least 1')
            return redirect('store:cart')
        
        update_cart_quantity(request, product_id, quantity)
        messages.success(request, 'Cart updated')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            cart = get_cart(request)
            total = cart_total(request)
            return JsonResponse({'success': True, 'total': total})
        
        return redirect('store:cart')
    return redirect('store:cart')


@login_required
def checkout(request):
    """Checkout page"""
    cart = get_cart(request)
    
    if not cart:
        messages.error(request, 'Your cart is empty')
        return redirect('store:cart')
    
    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address')
        phone_number = request.POST.get('phone_number')
        notes = request.POST.get('notes', '')
        
        if not shipping_address or not phone_number:
            messages.error(request, 'Please fill in all required fields')
            return render(request, 'store/checkout.html')
        
        # Create order
        total_amount = cart_total(request)
        discount_amount = 0
        original_total = 0
        
        cart_items = []
        for product_id, item_data in cart.items():
            try:
                product = Product.objects.get(id=product_id)
                quantity = item_data['quantity']
                original_total += product.price * quantity
                cart_items.append((product, quantity))
            except Product.DoesNotExist:
                continue
        
        discount_amount = original_total - total_amount
        
        order = Order.objects.create(
            user=request.user,
            total_amount=total_amount,
            discount_amount=discount_amount,
            shipping_address=shipping_address,
            phone_number=phone_number,
            notes=notes,
            status='pending'
        )
        
        # Create order items
        from .models import OrderItem
        for product, quantity in cart_items:
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.current_price,
                subtotal=product.current_price * quantity
            )
        
        # Clear cart
        request.session.pop('cart', None)
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('store:order_detail', order_id=order.id)
    
    cart_items = []
    total = 0
    
    for product_id, item_data in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            quantity = item_data['quantity']
            subtotal = product.current_price * quantity
            total += subtotal
            
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal,
            })
        except Product.DoesNotExist:
            continue
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'store/checkout.html', context)


@login_required
def order_list(request):
    """Display user's orders"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'orders': orders,
    }
    return render(request, 'store/order_list.html', context)


@login_required
def order_detail(request, order_id):
    """Display order details"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'store/order_detail.html', context)


def offers_list(request):
    """Display all active offers"""
    offers = Offer.objects.filter(
        is_active=True,
        valid_from__lte=timezone.now(),
        valid_to__gte=timezone.now()
    ).order_by('-is_featured', '-created_at')
    
    context = {
        'offers': offers,
    }
    return render(request, 'store/offers_list.html', context)


def search(request):
    """Search products"""
    query = request.GET.get('q', '')
    products = Product.objects.filter(is_active=True)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )
    
    context = {
        'products': products,
        'query': query,
    }
    return render(request, 'store/search_results.html', context)


