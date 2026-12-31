from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Category, Product, Color, PaymentMode, Sale, Vehicle


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Username', 'autocomplete': 'username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'autocomplete': 'current-password'}))


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = '__all__'
        widgets = {
            'address_line_2': forms.TextInput(),
            'email_id': forms.EmailInput(),
            'mobile_number': forms.TextInput(attrs={'inputmode': 'tel'}),
            'pin_code': forms.TextInput(attrs={'inputmode': 'numeric'}),
            'quantity': forms.NumberInput(attrs={'min': '1'}),
            'price': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
            'discount': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'

        self.fields['category'].queryset = Category.objects.filter(is_active=True)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)
        self.fields['color'].queryset = Color.objects.filter(is_active=True)
        self.fields['payment_mode'].queryset = PaymentMode.objects.filter(is_active=True)


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = (
            'category',
            'product',
            'color',
            'chassis_number',
            'vin_number',
            'bin_number',
            'mcu_number',
            'motor_number',
            'charger_number',
            'purchase_date',
            'purchase_price',
            'sale_price',
        )
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
            'purchase_price': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
            'sale_price': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

        self.fields['category'].queryset = Category.objects.filter(is_active=True)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)
        self.fields['color'].queryset = Color.objects.filter(is_active=True)
