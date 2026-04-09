from django.urls import path
from . import views

urlpatterns = [
    # ================= HOME =================
    path('', views.home, name='home'),

    # ================= PRODUCT =================
    path('product/<int:id>/', views.product_detail, name='product_detail'),

    # ================= CART =================
    path('cart/', views.cart_view, name='cart'),
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('increment/<int:variant_id>/', views.increment_cart, name='increment_cart'),
    path('decrement/<int:variant_id>/', views.decrement_cart, name='decrement_cart'),
    path('remove/<int:variant_id>/', views.remove_from_cart, name='remove_from_cart'),

    # ================= CHECKOUT =================
    path('checkout/', views.checkout, name='checkout'),

    # ================= AUTH =================
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),

    # ================= STATIC PAGES =================
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # ================= ADMIN DASHBOARD =================
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]