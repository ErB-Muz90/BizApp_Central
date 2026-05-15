from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, VendorApp, Screenshot

class ScreenshotInline(admin.TabularInline):
    model = Screenshot
    extra = 3 # Gives you 3 empty slots for images by default

@admin.register(VendorApp)
class VendorAppAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_kes', 'is_featured', 'vendor_name')
    list_filter = ('category', 'is_featured')
    search_fields = ('name', 'short_description', 'vendor_name')
    prepopulated_fields = {'slug': ('name',)} # Auto-fills slug as you type the name
    inlines = [ScreenshotInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}