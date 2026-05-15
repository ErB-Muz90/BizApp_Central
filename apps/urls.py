from django.urls import path
from . import views

app_name = 'apps'

urlpatterns = [
    path('', views.home, name='home'),
    path('apps/', views.app_list, name='app_list'),
    path('apps/category/<slug:category_slug>/', views.app_list, name='apps_by_category'),
    path('app/<slug:slug>/', views.app_detail, name='app_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]