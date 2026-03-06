
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from products.models import Product
from orders.models import Order, OrderItem
from inventory.models import IncomingGoods, OutgoingGoods
from django.db.models import Sum, F


from django.http import HttpResponseForbidden
from django.shortcuts import redirect

@login_required
def dashboard(request):
    # Cek role user
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    context = {'is_admin': is_admin}

    # Pisahkan akses dashboard admin dan customer
    if is_admin:
        # Total Penjualan: sum of all OrderItem.price * quantity (excluding cart)
        total_sales = OrderItem.objects.exclude(order__status='cart').aggregate(
            total=Sum(F('price') * F('quantity'))
        )['total'] or 0

        # Total Pembelian: sum of all IncomingGoods
        total_purchases = IncomingGoods.objects.aggregate(
            total=Sum('quantity')
        )['total'] or 0

        # Total Pesanan (Excluding cart)
        total_orders = Order.objects.exclude(status='cart').count()

        # Total Pelanggan (Non-staff users)
        from django.contrib.auth.models import User
        total_customers = User.objects.filter(is_staff=False).count()

        context.update({
            'total_sales': total_sales,
            'total_purchases': total_purchases,
            'total_orders': total_orders,
            'total_customers': total_customers,
        })
        return render(request, 'core/dashboard.html', context)
    else:
        # Dashboard untuk customer
        # Ambil data pesanan customer (Excluding cart)
        customer_orders = Order.objects.filter(customer=request.user).exclude(status='cart')
        total_orders = customer_orders.count()
        pending_orders = customer_orders.filter(status='pending').count()
        processing_orders = customer_orders.filter(status='diproses').count()
        completed_orders = customer_orders.filter(status='selesai').count()

        # Ambil 5 pesanan terbaru
        recent_orders = customer_orders.order_by('-created_at')[:5]

        # Hitung total untuk setiap pesanan terbaru
        for order in recent_orders:
            items = OrderItem.objects.filter(order=order)
            total = items.aggregate(
                total=Sum(F('price') * F('quantity'))
            )['total'] or 0
            order.total_price = total
            order.product_names = ", ".join([item.product.name for item in items])

        # Ambil produk terbaru (untuk rekomendasi)
        recent_products = Product.objects.all().order_by('-created_at')[:6]

        context.update({
            'total_orders': total_orders,
            'pending_orders': pending_orders,
            'processing_orders': processing_orders,
            'completed_orders': completed_orders,
            'recent_orders': recent_orders,
            'recent_products': recent_products,
        })
        return render(request, 'core/dashboard.html', context)
