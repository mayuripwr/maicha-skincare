"""
Admin configuration for Maicha store
"""
from django.contrib import admin
from .models import Profile, OTPVerification, Category, Product


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'date_of_birth', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'phone']


@admin.register(OTPVerification)
class OTPVerificationAdmin(admin.ModelAdmin):
    list_display = ['email', 'otp', 'created_at', 'is_verified']
    list_filter = ['is_verified']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'subtitle', 'order']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_featured', 'is_bestseller', 'is_active', 'stock']
    list_filter = ['category', 'is_featured', 'is_bestseller', 'is_active']
    list_editable = ['price', 'is_featured', 'is_bestseller', 'is_active', 'stock']
    search_fields = ['name', 'short_description']
    prepopulated_fields = {'slug': ('name',)}
    list_per_page = 20
