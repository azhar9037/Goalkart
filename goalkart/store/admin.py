from django.contrib import admin
from .models import Category, Product, ProductVariant, Order, OrderItem, Wishlist, Review

# ================= CATEGORY =================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

# ================= PRODUCT VARIANTS INLINE =================
class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1

# ================= PRODUCT =================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    list_editable = ('price',)
    inlines = [ProductVariantInline]

# ================= ORDER ITEM INLINE =================
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

# ================= ORDER =================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'paid', 'status', 'ordered_at')
    list_filter = ('paid', 'status', 'ordered_at')
    search_fields = ('user__username',)
    inlines = [OrderItemInline]

# ================= WISHLIST =================
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product')
    search_fields = ('user__username', 'product__name')

# ================= REVIEW =================
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('product__name', 'user__username')