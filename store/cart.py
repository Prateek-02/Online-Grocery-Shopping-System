"""Session-based cart utilities"""
from .models import Product
from django.conf import settings


def get_cart(request):
    """Get cart from session"""
    cart = request.session.get(settings.CART_SESSION_ID, {})
    return cart


def add_to_cart(request, product_id, quantity=1):
    """Add product to cart"""
    cart = get_cart(request)
    product_id = str(product_id)
    
    if product_id in cart:
        cart[product_id]['quantity'] += quantity
    else:
        cart[product_id] = {'quantity': quantity}
    
    request.session[settings.CART_SESSION_ID] = cart
    request.session.modified = True
    return cart


def remove_from_cart(request, product_id):
    """Remove product from cart"""
    cart = get_cart(request)
    product_id = str(product_id)
    
    if product_id in cart:
        del cart[product_id]
    
    request.session[settings.CART_SESSION_ID] = cart
    request.session.modified = True
    return cart


def update_cart_quantity(request, product_id, quantity):
    """Update product quantity in cart"""
    cart = get_cart(request)
    product_id = str(product_id)
    
    if product_id in cart:
        cart[product_id]['quantity'] = quantity
        if quantity <= 0:
            del cart[product_id]
    
    request.session[settings.CART_SESSION_ID] = cart
    request.session.modified = True
    return cart


def cart_total(request):
    """Calculate total cart value with offers"""
    cart = get_cart(request)
    total = 0
    
    for product_id, item_data in cart.items():
        try:
            product = Product.objects.get(id=int(product_id))
            quantity = item_data['quantity']
            total += product.current_price * quantity
        except Product.DoesNotExist:
            continue
    
    return total


def cart_item_count(request):
    """Get total number of items in cart"""
    cart = get_cart(request)
    return sum(item['quantity'] for item in cart.values())

