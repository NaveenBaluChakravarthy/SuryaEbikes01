from datetime import datetime
from decimal import Decimal, InvalidOperation

from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone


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


class Parameters(models.Model):
    class DataType(models.TextChoices):
        TEXT = 'text', 'Text'
        INTEGER = 'integer', 'Integer'
        DECIMAL = 'decimal', 'Decimal'
        BOOLEAN = 'boolean', 'Boolean'

    parameter = models.CharField(max_length=150, unique=True)
    parameter_data_type = models.CharField(
        max_length=20,
        choices=DataType.choices,
        default=DataType.TEXT,
    )
    value = models.TextField(blank=True)

    class Meta:
        verbose_name = "Parameter"
        verbose_name_plural = "Parameters"

    @classmethod
    def get_value(cls, parameter, default=None, cast=None):
        try:
            row = cls.objects.only('parameter_data_type', 'value').get(parameter=parameter)
        except cls.DoesNotExist:
            return default

        if cast is not None:
            try:
                return cast(row.value)
            except (TypeError, ValueError):
                return default
        if row.parameter_data_type == cls.DataType.INTEGER:
            try:
                return int(row.value)
            except (TypeError, ValueError):
                return default
        if row.parameter_data_type == cls.DataType.DECIMAL:
            try:
                return Decimal(row.value)
            except (TypeError, ValueError, InvalidOperation):
                return default
        if row.parameter_data_type == cls.DataType.BOOLEAN:
            return row.value.strip().lower() in ('true', '1', 'yes', 'on')
        return row.value

    def __str__(self):
        return self.parameter


class Vehicle(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='vehicles')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='vehicles')
    color = models.ForeignKey(Color, on_delete=models.PROTECT, related_name='vehicles')
    chassis_number = models.CharField(max_length=100, unique=True)
    vin_number = models.CharField(max_length=100)
    bin_number = models.CharField(max_length=100)
    mcu_number = models.CharField(max_length=100)
    motor_number = models.CharField(max_length=100)
    charger_number = models.CharField(max_length=100)
    purchase_date = models.DateField()
    purchase_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    sale_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.chassis_number} - {self.product}"


class Sale(models.Model):
    invoice_number = models.CharField(max_length=30, unique=True, editable=False, blank=True)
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
    def subtotal(self):
        return self.price * self.quantity

    @property
    def total_amount(self):
        return self.taxable_amount + self.total_tax

    @property
    def taxable_amount(self):
        amount = self.subtotal - self.discount
        return max(amount, 0)

    @property
    def cgst_rate(self):
        return Parameters.get_value('CGST_RATE', Decimal('0'))

    @property
    def sgst_rate(self):
        return Parameters.get_value('SGST_RATE', Decimal('0'))

    @property
    def cgst_amount(self):
        return self.taxable_amount * self.cgst_rate / 100

    @property
    def sgst_amount(self):
        return self.taxable_amount * self.sgst_rate / 100

    @property
    def total_tax(self):
        return self.cgst_amount + self.sgst_amount

    @staticmethod
    def financial_year_for(date):
        if date.month >= 4:
            start_year = date.year
        else:
            start_year = date.year - 1
        return start_year, f"{start_year}-{str(start_year + 1)[-2:]}"

    def save(self, *args, **kwargs):
        if not self.invoice_number:
            invoice_date = timezone.localtime(timezone.now()).date()
            start_year, financial_year = self.financial_year_for(invoice_date)
            fy_start = datetime(start_year, 4, 1).date()
            fy_end = datetime(start_year + 1, 4, 1).date()
            serial = Sale.objects.filter(
                created_at__gte=timezone.make_aware(datetime.combine(fy_start, datetime.min.time())),
                created_at__lt=timezone.make_aware(datetime.combine(fy_end, datetime.min.time())),
            ).count() + 1
            self.invoice_number = f"FY{financial_year}/{serial:05d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer_name} - {self.product}"
