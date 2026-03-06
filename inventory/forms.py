from django import forms
from .models import IncomingGoods, OutgoingGoods
from products.models import Product


class IncomingGoodsForm(forms.ModelForm):
    class Meta:
        model = IncomingGoods
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Masukkan jumlah barang',
                'min': '1',
                'required': True
            })
        }
        labels = {
            'product': 'Produk',
            'quantity': 'Jumlah'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show products that have stock
        self.fields['product'].queryset = Product.objects.all()


class OutgoingGoodsForm(forms.ModelForm):
    class Meta:
        model = OutgoingGoods
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'quantity': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Masukkan jumlah barang',
                'min': '1',
                'required': True
            })
        }
        labels = {
            'product': 'Produk',
            'quantity': 'Jumlah'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show products that have stock > 0
        self.fields['product'].queryset = Product.objects.filter(stock__gt=0)

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        quantity = cleaned_data.get('quantity')

        if product and quantity:
            if quantity > product.stock:
                raise forms.ValidationError(
                    f'Stok tidak mencukupi! Stok tersedia: {product.stock} unit'
                )

        return cleaned_data
