from django.contrib import admin
from .models import IncomingGoods, OutgoingGoods, Location, Asset

@admin.register(IncomingGoods)
class IncomingGoodsAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'received_at')

@admin.register(OutgoingGoods)
class OutgoingGoodsAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'sent_at')

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('nama_lab', 'kode_lab', 'kapasitas')
    search_fields = ('nama_lab', 'kode_lab')

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('nama_asset', 'kode_asset', 'location')
    search_fields = ('nama_asset', 'kode_asset')
    list_filter = ('location',)
