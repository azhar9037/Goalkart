# context_processors.py
from .models import Category

def global_context(request):
    cart = request.session.get('cart', {})
    cart_count = sum(cart.values())
    categories = Category.objects.all()
    return {'cart_count': cart_count, 'categories': categories}