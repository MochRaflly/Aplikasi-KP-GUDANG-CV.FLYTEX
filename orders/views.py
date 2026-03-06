from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from products.models import Product
from django.db.models import Sum, F
from django.contrib import messages
from django.urls import reverse

@login_required
def order_list(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()

    if is_admin:
        # Admin sees all orders except those still in cart
        orders = Order.objects.exclude(status='cart').order_by('-created_at')
    else:
        # Customer sees their own orders except those still in cart
        orders = Order.objects.filter(customer=request.user).exclude(status='cart').order_by('-created_at')

    for order in orders:
        items = OrderItem.objects.filter(order=order)
        total = items.aggregate(
            total=Sum(F('price') * F('quantity'))
        )['total'] or 0
        order.total_price = total
        # Ambil nama produk untuk ditampilkan
        order.product_names = ", ".join([item.product.name for item in items])
        # Ambil foto produk pertama untuk ditampilkan di list
        first_item = items.first()
        if first_item and first_item.product.photo:
            order.first_product_photo = first_item.product.photo.url
        else:
            order.first_product_photo = None

    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'is_admin': is_admin
    })

@login_required
def order_create(request):
    return render(request, 'orders/order_form.html')

@login_required
def order_detail(request, pk):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    
    if is_admin:
        order = get_object_or_404(Order, pk=pk)
    else:
        order = get_object_or_404(Order, pk=pk, customer=request.user)
    
    items = OrderItem.objects.filter(order=order)
    for item in items:
        item.total_price = item.price * item.quantity
    
    total_price = items.aggregate(total=Sum(F('price') * F('quantity')))['total'] or 0
    
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'items': items,
        'total_price': total_price,
        'is_admin': is_admin
    })

@login_required
def order_admin_list(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')
    orders = Order.objects.exclude(status='cart').order_by('-created_at')
    # Annotate each order with total_price and product names
    for order in orders:
        items = OrderItem.objects.filter(order=order)
        total = items.aggregate(
            total=Sum(F('price') * F('quantity'))
        )['total'] or 0
        order.total_price = total
        order.product_names = ", ".join([item.product.name for item in items])
        # Ambil foto produk pertama
        first_item = items.first()
        if first_item and first_item.product.photo:
            order.first_product_photo = first_item.product.photo.url
        else:
            order.first_product_photo = None
            
    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'is_admin': True
    })

@login_required
def order_process(request, pk):
    return render(request, 'orders/order_detail.html')

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    
    # Ambil quantity dari request, default ke 1
    quantity = int(request.GET.get('quantity', 1))
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))

    if product.stock < quantity:
        messages.error(request, f'Maaf, stok {product.name} tidak mencukupi (Tersedia: {product.stock}).')
        return redirect('products:product_detail', pk=product_id)
    
    if product.stock <= 0:
        messages.error(request, f'Maaf, stok {product.name} sedang habis.')
        return redirect('products:product_list')
    
    # Dapatkan atau buat order dengan status 'cart' untuk user ini
    order, created = Order.objects.get_or_create(
        customer=request.user,
        status='cart'
    )
    
    # Tambahkan item ke order (cart)
    order_item, item_created = OrderItem.objects.get_or_create(
        order=order,
        product=product,
        defaults={'price': product.price, 'quantity': quantity}
    )
    
    if not item_created:
        order_item.quantity += quantity
        order_item.save()
        messages.success(request, f'Jumlah {product.name} di keranjang diperbarui.')
    else:
        messages.success(request, f'{product.name} ({quantity} unit) berhasil ditambahkan ke keranjang.')
        
    return redirect('orders:cart_detail')

@login_required
def cart_detail(request):
    order = Order.objects.filter(customer=request.user, status='cart').first()
    
    if order:
        items = OrderItem.objects.filter(order=order)
        for item in items:
            item.total_price = item.price * item.quantity
        order.items_list = items
        order.grand_total = sum(item.total_price for item in items)
    else:
        order = None
        
    return render(request, 'orders/cart_detail.html', {'order': order})

@login_required
def remove_from_cart(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__customer=request.user, order__status='cart')
    product_name = order_item.product.name
    order_item.delete()
    messages.success(request, f'{product_name} dihapus dari keranjang.')
    return redirect('orders:cart_detail')

@login_required
def checkout(request):
    order = Order.objects.filter(customer=request.user, status='cart').first()
    
    if not order or not OrderItem.objects.filter(order=order).exists():
        messages.error(request, 'Keranjang belanja Anda kosong.')
        return redirect('products:product_list')
    
    # Update stok produk
    for item in order.items.all():
        if item.product.stock < item.quantity:
            messages.error(request, f'Stok {item.product.name} tidak mencukupi.')
            return redirect('orders:cart_detail')
        
    # Proses checkout
    for item in order.items.all():
        item.product.stock -= item.quantity
        item.product.save()
        
    order.status = 'pending'
    order.save()
    
    messages.success(request, 'Pesanan Anda berhasil dibuat!')
    return redirect('orders:order_list')
