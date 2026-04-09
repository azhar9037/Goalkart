from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q

from .models import Product, ProductVariant, Category, Order, OrderItem, Review

# ================= HELPERS =================
def staff_required(user):
    return user.is_staff


# ================= HOME =================
def home(request):
    category_id = request.GET.get('category')
    query = request.GET.get('q')
    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    carousel_images = ['new1.jpg', 'new3.jpg', 'new2.jpg', 'new4.jpg']
    categories = Category.objects.all()
    cart_count = sum(request.session.get('cart', {}).values())

    context = {
        'products': products,
        'carousel_images': carousel_images,
        'categories': categories,
        'cart_count': cart_count
    }
    return render(request, 'home.html', context)


# ================= PRODUCT DETAIL =================
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = product.reviews.all()  # fixed RelatedManager issue
    cart_count = sum(request.session.get('cart', {}).values())
    categories = Category.objects.all()

    return render(request, 'product_detail.html', {
        'product': product,
        'reviews': reviews,
        'cart_count': cart_count,
        'categories': categories
    })


# ================= AUTHENTICATION =================
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect('home')

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')

        messages.error(request, "Invalid username or password!")
        return redirect('login')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('home')


# ================= CART =================
def add_to_cart(request):
    if request.method == "POST":
        variant_id = request.POST.get("variant_id")
        variant = get_object_or_404(ProductVariant, id=variant_id)

        if variant.stock <= 0:
            messages.error(request, "This size is out of stock!")
            return redirect("product_detail", id=variant.product.id)

        cart = request.session.get("cart", {})
        cart[str(variant_id)] = cart.get(str(variant_id), 0) + 1
        request.session["cart"] = cart

        messages.success(request, f"{variant.product.name} (Size {variant.size}) added to cart.")
        return redirect("cart")

    return redirect("home")


def cart_view(request):
    cart = request.session.get("cart", {})
    variants = ProductVariant.objects.filter(id__in=cart.keys())
    cart_items, total = [], 0

    for variant in variants:
        quantity = cart[str(variant.id)]
        subtotal = variant.product.price * quantity
        total += subtotal
        cart_items.append({
            "variant": variant,
            "product": variant.product,
            "quantity": quantity,
            "subtotal": subtotal
        })

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total,
        "cart_count": sum(cart.values())
    })


def increment_cart(request, variant_id):
    cart = request.session.get("cart", {})
    variant = get_object_or_404(ProductVariant, id=variant_id)

    if variant.stock > cart.get(str(variant_id), 0):
        cart[str(variant_id)] = cart.get(str(variant_id), 0) + 1
        request.session["cart"] = cart

    return redirect("cart")


def decrement_cart(request, variant_id):
    cart = request.session.get("cart", {})
    if str(variant_id) in cart:
        cart[str(variant_id)] -= 1
        if cart[str(variant_id)] <= 0:
            del cart[str(variant_id)]
        request.session["cart"] = cart
    return redirect("cart")


def remove_from_cart(request, variant_id):
    cart = request.session.get("cart", {})
    if str(variant_id) in cart:
        del cart[str(variant_id)]
    request.session["cart"] = cart
    messages.info(request, "Item removed from cart.")
    return redirect("cart")


# ================= CHECKOUT =================
@login_required
def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        messages.warning(request, "Your cart is empty!")
        return redirect("cart")

    variants = ProductVariant.objects.filter(id__in=cart.keys())
    total = 0
    order = Order.objects.create(user=request.user, total_price=0, paid=True)

    for variant in variants:
        quantity = cart[str(variant.id)]
        if quantity > variant.stock:
            messages.error(request, f"Not enough stock for {variant.product.name} (Size {variant.size})")
            order.delete()
            return redirect("cart")

        subtotal = variant.product.price * quantity
        total += subtotal
        OrderItem.objects.create(order=order, variant=variant, quantity=quantity)
        variant.stock -= quantity
        variant.save()

    order.total_price = total
    order.save()
    request.session["cart"] = {}

    return render(request, "checkout_success.html", {"order": order})


# ================= STATIC PAGES =================
def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


# ================= ADMIN DASHBOARD =================
@login_required
@user_passes_test(staff_required)
def admin_dashboard(request):
    products_count = Product.objects.count()
    categories_count = Category.objects.count()
    orders_count = Order.objects.count()
    return render(request, 'admin_dashboard.html', {
        'products_count': products_count,
        'categories_count': categories_count,
        'orders_count': orders_count
    })