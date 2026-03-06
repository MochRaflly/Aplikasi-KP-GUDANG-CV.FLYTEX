from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product

def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'products/product_list.html', {'products': products})

@login_required
def product_manage_list(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'products/product_manage_list.html', {'products': products})

@login_required
def product_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')
        stock = request.POST.get('stock', 0)
        photo = request.FILES.get('photo')
        
        print(f"DEBUG: Creating product {name}, price {price}, photo {photo}")
        
        try:
            product = Product(
                name=name, 
                price=price, 
                description=description,
                stock=stock
            )
            if photo:
                product.photo = photo
            product.save()
            print(f"DEBUG: Product saved successfully with ID {product.id}. Photo: {product.photo.name if product.photo else 'None'}")
            messages.success(request, f'Produk "{product.name}" berhasil ditambahkan.')
            return redirect(reverse('products:product_manage_list'))
        except Exception as e:
            print(f"DEBUG: Error saving product: {e}")
            messages.error(request, f"Gagal menambahkan produk: {e}")
            
    return render(request, 'products/product_form.html', {'title': 'Tambah Produk'})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})

@login_required
def product_edit(request, pk):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')
        
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.description = request.POST.get('description')
        product.stock = request.POST.get('stock', 0)
        
        photo = request.FILES.get('photo')
        print(f"DEBUG: Editing product {product.id}, new photo: {photo}")
        
        if photo:
            product.photo = photo
            
        try:
            product.save()
            print(f"DEBUG: Product {product.id} updated. Photo: {product.photo.name if product.photo else 'None'}")
            messages.success(request, f'Produk "{product.name}" berhasil diperbarui.')
            return redirect(reverse('products:product_manage_list'))
        except Exception as e:
            print(f"DEBUG: Error updating product: {e}")
            messages.error(request, f"Gagal memperbarui produk: {e}")
            
    return render(request, 'products/product_form.html', {
        'product': product,
        'title': 'Edit Produk'
    })

@login_required
def product_delete(request, pk):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Produk "{product_name}" berhasil dihapus!')
        return redirect(reverse('products:product_manage_list'))

    return render(request, 'products/product_confirm_delete.html', {'object': product})
