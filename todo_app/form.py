from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "__all__"

        widgets = {
            "shopkeeper": forms.Select(attrs={
                'class': 'form-select'
            }),
            "name": forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter product name'
            }),
            "description": forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Enter product description',
                
            }),
            "image": forms.ClearableFileInput(attrs={
                'class': 'form-input',
            }),
            "price": forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter price'
            }),
            "quantity": forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter quantity'
            }),
        }
