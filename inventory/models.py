from django.db import models
from products.models import Product

class IncomingGoods(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Incoming {self.product.name} x {self.quantity}"

class OutgoingGoods(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Outgoing {self.product.name} x {self.quantity}"

class Location(models.Model):
    nama_lab = models.CharField(max_length=50)
    kode_pedoman = models.CharField(max_length=20, blank=True, null=True)
    kode_lab = models.CharField(max_length=20, unique=True)
    kapasitas = models.IntegerField()

    def __str__(self):
        return self.nama_lab

class Asset(models.Model):
    nama_asset = models.CharField(max_length=100)
    kode_asset = models.CharField(max_length=50, unique=True)
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='assets')
    spesifikasi = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nama_asset
