from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from .models import IncomingGoods, OutgoingGoods
from .forms import IncomingGoodsForm, OutgoingGoodsForm
from products.models import Product


@login_required
def incominggoods_list(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')
    incoming_goods = IncomingGoods.objects.select_related('product').order_by('-received_at')
    return render(request, 'inventory/incominggoods_list.html', {'incoming_goods': incoming_goods})


@login_required
def incominggoods_create(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = IncomingGoodsForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                incoming_goods = form.save()
                # Increase product stock
                product = incoming_goods.product
                product.stock += incoming_goods.quantity
                product.save()

            messages.success(request, f'Barang masuk berhasil ditambahkan! Stok {product.name} sekarang: {product.stock} unit')
            return redirect('inventory:incominggoods_list')
    else:
        form = IncomingGoodsForm()

    return render(request, 'inventory/incominggoods_form.html', {'form': form})


@login_required
def incominggoods_edit(request, pk):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')

    incoming_goods = get_object_or_404(IncomingGoods, pk=pk)

    if request.method == 'POST':
        form = IncomingGoodsForm(request.POST, instance=incoming_goods)
        if form.is_valid():
            form.save()
            messages.success(request, 'Barang masuk berhasil diupdate!')
            return redirect('inventory:incominggoods_list')
    else:
        form = IncomingGoodsForm(instance=incoming_goods)

    return render(request, 'inventory/incominggoods_form.html', {'form': form})


@login_required
def outgoinggoods_list(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')
    outgoing_goods = OutgoingGoods.objects.select_related('product').order_by('-sent_at')
    return render(request, 'inventory/outgoinggoods_list.html', {'outgoing_goods': outgoing_goods})


@login_required
def outgoinggoods_create(request):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')

    if request.method == 'POST':
        form = OutgoingGoodsForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                outgoing_goods = form.save()
                # Decrease product stock
                product = outgoing_goods.product
                product.stock -= outgoing_goods.quantity
                product.save()

            messages.success(request, f'Barang keluar berhasil ditambahkan! Stok {product.name} sekarang: {product.stock} unit')
            return redirect('inventory:outgoinggoods_list')
    else:
        form = OutgoingGoodsForm()

    return render(request, 'inventory/outgoinggoods_form.html', {'form': form})


@login_required
def outgoinggoods_edit(request, pk):
    is_admin = request.user.is_superuser or request.user.groups.filter(name='Admin').exists()
    if not is_admin:
        return redirect('core:dashboard')

    outgoing_goods = get_object_or_404(OutgoingGoods, pk=pk)

    if request.method == 'POST':
        form = OutgoingGoodsForm(request.POST, instance=outgoing_goods)
        if form.is_valid():
            form.save()
            messages.success(request, 'Barang keluar berhasil diupdate!')
            return redirect('inventory:outgoinggoods_list')
    else:
        form = OutgoingGoodsForm(instance=outgoing_goods)

    return render(request, 'inventory/outgoinggoods_form.html', {'form': form})
