from django.db import models
from django.core.validators import MinValueValidator


class LookupModel(models.Model):
    name = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(LookupModel):
    class Meta:
        verbose_name_plural = "Categories"


class Product(LookupModel):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products')
    class Meta:
        verbose_name_plural = "Products"

class Color(LookupModel):
    class Meta:
        verbose_name_plural = "Colors"


class PaymentMode(LookupModel):

    class Meta:
        verbose_name_plural = "PaymentModes"


class Sale(models.Model):
    customer_name = models.CharField(max_length=150)
    mobile_number = models.CharField(max_length=20)
    email_id = models.EmailField()
    address_line_1 = models.CharField(max_length=255)
    address_line_2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=10)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    color = models.ForeignKey(Color, on_delete=models.PROTECT)
    chassis_number = models.CharField(max_length=100, unique=True)
    vin_number = models.CharField(max_length=100, unique=True)
    bin_number = models.CharField(max_length=100, unique=True)
    mcu_number = models.CharField(max_length=100)
    motor_number = models.CharField(max_length=100)
    charger_number = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.PositiveIntegerField(default=1)
    discount = models.DecimalField(max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    payment_mode = models.ForeignKey(PaymentMode, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def total_amount(self):
        subtotal = self.price * self.quantity
        return subtotal - self.discount

    def __str__(self):
        return f"{self.customer_name} - {self.product}"
