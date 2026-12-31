from django.contrib import admin
from .models import Category, Product, Color, PaymentMode, Sale, Parameters, Vehicle


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    list_filter = ('is_active',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_active')
    list_filter = ('category', 'is_active')


@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')


@admin.register(PaymentMode)
class PaymentModeAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'product', 'quantity', 'price', 'payment_mode', 'created_at')
    list_filter = ('category', 'product', 'payment_mode', 'created_at')
    search_fields = ('customer_name', 'mobile_number', 'chassis_number', 'vin_number', 'bin_number')


@admin.register(Parameters)
class ParametersAdmin(admin.ModelAdmin):
    list_display = ('parameter', 'parameter_data_type', 'value')
    list_editable = ('parameter_data_type', 'value')
    search_fields = ('parameter', 'value')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        'chassis_number',
        'product',
        'category',
        'color',
        'purchase_date',
        'purchase_price',
        'sale_price',
    )
    list_filter = ('category', 'product', 'color', 'purchase_date')
    search_fields = (
        'chassis_number',
        'vin_number',
        'bin_number',
        'mcu_number',
        'motor_number',
        'charger_number',
    )
