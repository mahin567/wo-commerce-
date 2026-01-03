from django.contrib import admin
from .models import Category, Product, ProductImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
    fields = ('image', 'alt_text')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'available', 'created_at']
    list_editable = ['price', 'available']
    list_filter = ['category', 'available', 'price']
    search_fields = ['name', 'description', 'overview', 'material']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']
    inlines = [ProductImageInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'price', 'available')
        }),
        ('Description & Overview', {
            'fields': ('overview', 'description', 'features'),
            'classes': ('collapse',)
        }),
        ('Technical Specifications', {
            'fields': ('material', 'design', 'style_features', 'gender', 'weight'),
            'classes': ('collapse',)
        }),
        ('Images', {
            'fields': ('image', 'thumbnail'),  # thumbnail is now explicitly editable here
        }),
    )