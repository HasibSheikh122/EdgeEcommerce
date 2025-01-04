from typing import Any
from django.shortcuts import render, redirect
from django.db.models import Q
import random
# import View
from django.views.generic import ListView, DetailView, TemplateView

# Models
from App_Shop.models import Product, Category, Slider
from django.contrib import messages

#Mixin
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class AllProuctsView(TemplateView):
    template_name = 'App_Shop/category.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['allcategory'] = Category.objects.all()
        return context
        
  
    
    

class Home(ListView):
    model = Product
    paginate_by = 8
    template_name = 'App_Shop/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["catagory"] = Category.objects.all()
        return context
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["slider"] = Slider.objects.all()
        return context 
    
class ProductDetail(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'App_Shop/product_detail.html'
    
class SearchView(LoginRequiredMixin, TemplateView):
    template_name = 'App_Shop/search.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        kw = self.request.GET.get('searched')
        results = Product.objects.filter(Q(name__icontains=kw) | Q(detail_text__icontains=kw) | Q(preview_text__icontains=kw))
        context['results'] = results
        return context
    

    
