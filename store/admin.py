from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Brand, Product, Offer, Cart, CartItem, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'product_count', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at']

    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Products'


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'product_count']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = 'Products'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'image_preview', 'category', 'brand', 'price', 'current_price_display', 'stock_quantity', 'is_featured', 'is_active']
    list_filter = ['category', 'brand', 'is_featured', 'is_organic', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at', 'image_preview_large']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description')
        }),
        ('Product Image', {
            'fields': ('image', 'image_preview_large'),
            'description': 'Upload a high-quality image for this product. Recommended size: 600x400px or larger.'
        }),
        ('Categorization', {
            'fields': ('category', 'brand', 'unit')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'stock_quantity')
        }),
        ('Additional Info', {
            'fields': ('is_organic', 'is_featured', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 50px; max-height: 50px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url
            )
        return format_html('<span style="color: #999;">No image</span>')
    image_preview.short_description = 'Image'

    def image_preview_large(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 300px; max-height: 300px; object-fit: contain; border: 1px solid #ddd; border-radius: 4px; padding: 5px;" />',
                obj.image.url
            )
        return format_html('<p style="color: #999;">No image uploaded. Upload an image to see preview here.</p>')
    image_preview_large.short_description = 'Image Preview'

    def current_price_display(self, obj):
        if obj.has_active_offer():
            return format_html(
                '<span style="color: red;">₹{} <del style="color: gray;">₹{}</del></span>',
                obj.current_price,
                obj.price
            )
        return f"₹{obj.price}"
    current_price_display.short_description = 'Current Price'


class OfferAdmin(admin.ModelAdmin):
    list_display = ['name', 'discount_display', 'valid_period', 'is_active', 'is_valid']
    list_filter = ['is_active', 'is_featured', 'discount_type', 'valid_from', 'valid_to']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'current_uses', 'is_valid']
    filter_horizontal = ['products', 'categories']
    fieldsets = (
        ('Offer Information', {
            'fields': ('name', 'description', 'is_featured')
        }),
        ('Discount Details', {
            'fields': ('discount_type', 'discount_percentage', 'discount_amount')
        }),
        ('Products & Categories', {
            'fields': ('products', 'categories')
        }),
        ('Validity & Usage', {
            'fields': ('valid_from', 'valid_to', 'is_active', 'minimum_purchase', 'max_uses', 'current_uses')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def discount_display(self, obj):
        if obj.discount_type == 'percentage':
            return f"{obj.discount_percentage}% OFF"
        return f"₹{obj.discount_amount} OFF"
    discount_display.short_description = 'Discount'

    def valid_period(self, obj):
        return f"{obj.valid_from.date()} to {obj.valid_to.date()}"
    valid_period.short_description = 'Valid Period'

    def is_valid(self, obj):
        return obj.is_valid()
    is_valid.boolean = True


admin.site.register(Offer, OfferAdmin)


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ['subtotal', 'subtotal_with_offer']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'items_count', 'total_display', 'created_at']
    search_fields = ['user__username']
    readonly_fields = ['created_at', 'updated_at', 'total', 'total_with_offers']
    inlines = [CartItemInline]

    def items_count(self, obj):
        return obj.items.count()
    items_count.short_description = 'Items'

    def total_display(self, obj):
        return f"₹{obj.total_with_offers}"
    total_display.short_description = 'Total'


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['subtotal']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status', 'status_badge', 'total_amount', 'created_at', 'updated_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'phone_number']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']  # Allow quick status update from list view
    inlines = [OrderItemInline]
    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'status', 'created_at', 'updated_at')
        }),
        ('Pricing', {
            'fields': ('total_amount', 'discount_amount')
        }),
        ('Delivery Details', {
            'fields': ('shipping_address', 'phone_number', 'notes')
        }),
    )
    actions = ['mark_processing', 'mark_shipped', 'mark_delivered', 'mark_cancelled']
    
    def status_badge(self, obj):
        colors = {
            'pending': 'secondary',
            'processing': 'warning',
            'shipped': 'info',
            'delivered': 'success',
            'cancelled': 'danger'
        }
        color = colors.get(obj.status, 'secondary')
        return format_html(
            '<span class="badge bg-{}">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def mark_processing(self, request, queryset):
        queryset.update(status='processing')
        self.message_user(request, f'{queryset.count()} order(s) marked as Processing.')
    mark_processing.short_description = 'Mark selected orders as Processing'
    
    def mark_shipped(self, request, queryset):
        queryset.update(status='shipped')
        self.message_user(request, f'{queryset.count()} order(s) marked as Shipped.')
    mark_shipped.short_description = 'Mark selected orders as Shipped'
    
    def mark_delivered(self, request, queryset):
        queryset.update(status='delivered')
        self.message_user(request, f'{queryset.count()} order(s) marked as Delivered.')
    mark_delivered.short_description = 'Mark selected orders as Delivered'
    
    def mark_cancelled(self, request, queryset):
        queryset.update(status='cancelled')
        self.message_user(request, f'{queryset.count()} order(s) marked as Cancelled.')
    mark_cancelled.short_description = 'Mark selected orders as Cancelled'

