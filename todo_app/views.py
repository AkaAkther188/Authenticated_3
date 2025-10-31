from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product
from .form import ProductForm
from django.contrib import messages

# Create your views here.
from django.shortcuts import render

def home(request):
    if request.user.is_authenticated:
        return render(request, "home.html")
    else:
        return redirect('signin')



@login_required
def dashboard(request):
    products = Product.objects.filter(shopkeeper=request.user)
    return render(request, 'dashboard.html', {'products': products})

@login_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.shopkeeper = request.user
            product.save()
            messages.success(request, 'Product added successfully!')
            return redirect('dashboard')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form})

@login_required
def edit_product(request, id):
    product = get_object_or_404(Product, id=id, shopkeeper=request.user)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        messages.success(request, 'Product updated successfully!')
        return redirect('dashboard')
    return render(request, 'product_form.html', {'form': form})

@login_required
def delete_product(request, id):
    product = get_object_or_404(Product, id=id, shopkeeper=request.user)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('dashboard')
    return render(request, 'product_form.html', {'product': product})