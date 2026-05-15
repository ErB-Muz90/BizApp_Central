from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="FontAwesome class (e.g., 'fa-utensils') or an emoji")

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class VendorApp(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='apps')
    short_description = models.CharField(max_length=300)
    full_description = models.TextField()
    price_kes = models.IntegerField(help_text="Monthly price in Kenyan Shillings (KES)")
    vendor_name = models.CharField(max_length=200)
    vendor_email = models.EmailField()
    demo_link = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    featured_order = models.IntegerField(default=0, help_text="Higher number = lower priority")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Screenshot(models.Model):
    app = models.ForeignKey(VendorApp, on_delete=models.CASCADE, related_name='screenshots')
    # Changed from ImageField to FileField to bypass Pillow dependency
    image = models.FileField(upload_to='screenshots/') 
    caption = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']