from django.shortcuts import render, redirect

from .models import Product
from .form import ProductForm
from django.contrib import messages



def home(request):
    if request.user.is_authenticated:
        return render(request, "home.html")
    else:
        return redirect('registration')

 


def dashboard(request):
    if request.user.is_authenticated:
        products = Product.objects.filter(shopkeeper=request.user)
        return render(request, 'dashboard.html', {'products': products})
    return redirect('registration')


def add_product(request):
    
    if request.user.is_authenticated:
        form = ProductForm()
        if request.method == 'POST':
            form = ProductForm(request.POST, request.FILES)
            if form.is_valid():
                product = form.save(commit=False)
                product.shopkeeper = request.user
                product.save()
                messages.success(request, 'Product added successfully!')
                return redirect('dashboard')
    
        return render(request, 'product_form.html', {'form': form})
    return redirect('registration')

def edit_product(request, id):
    if request.user.is_authenticated:
        product = Product.objects.get(id=id)
        form = ProductForm(instance=product)
        if request.method=='POST':
            form = ProductForm(request.POST,request.FILES,instance=product)
            if form.is_valid():
                form.save()
                messages.success(request, 'Product updated successfully!')
                return redirect('dashboard')
        return render(request, 'product_form.html', {'form': form})
    return redirect('registration')

def delete_product(request,id):
    if request.user.is_authenticated:
        product = Product.objects.get(id=id)
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('dashboard')
       