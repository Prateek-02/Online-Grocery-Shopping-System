"""Context processors for templates"""
from .cart import get_cart, cart_item_count, cart_total
from .models import Category


def cart(request):
    """Make cart data available to all templates"""
    return {
        'cart': get_cart(request),
        'cart_item_count': cart_item_count(request),
        'cart_total': cart_total(request),
    }


def categories(request):
    """Make categories available to all templates"""
    return {
        'categories': Category.objects.filter(is_active=True),
    }

