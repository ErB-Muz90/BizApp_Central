from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import VendorApp, Category
from .forms import ContactForm

def home(request):
    # Fetch top featured apps for home display
    featured_apps = VendorApp.objects.filter(is_featured=True).order_by('featured_order')[:6]
    categories = Category.objects.all()
    return render(request, 'apps/home.html', {
        'featured_apps': featured_apps,
        'categories': categories
    })

def app_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    apps = VendorApp.objects.all().order_by('-created_at')
    
    # 8. Basic Search Logic
    query = request.GET.get('q')
    if query:
        apps = apps.filter(
            Q(name__icontains=query) | Q(short_description__icontains=query)
        )

    # 8. Category Filtering Logic
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        apps = apps.filter(category=category)

    return render(request, 'apps/app_list.html', {
        'category': category,
        'categories': categories,
        'apps': apps,
        'search_query': query or ''
    })

def app_detail(request, slug):
    app = get_object_or_404(VendorApp, slug=slug)
    return render(request, 'apps/app_detail.html', {'app': app})

def about(request):
    return render(request, 'apps/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # 9. Print to terminal console for MVP verification
            print("\n" + "="*40)
            print(f"NEW INQUIRY RECEIVED")
            print(f"From: {form.cleaned_data['name']} ({form.cleaned_data['email']})")
            print(f"Message: {form.cleaned_data['message']}")
            print("="*40 + "\n")
            
            messages.success(request, "Thank you! Your message has been received.")
            return redirect('apps:contact')
    else:
        form = ContactForm()
    return render(request, 'apps/contact.html', {'form': form})