from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Color, Parameters, PaymentMode, Product, Sale


class InvoiceTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='invoice-user', password='test-pass')
        for parameter, value in [
            ('CGST_RATE', '9'),
            ('SGST_RATE', '9'),
            ('BANK_NAME', 'Test Bank'),
            ('ACCOUNT_NAME', 'Surya E-Bikes'),
            ('ACCOUNT_NUMBER', '1234567890'),
            ('IFSC_CODE', 'TEST0001234'),
            ('BRANCH_NAME', 'Madathukulam'),
        ]:
            data_type = 'decimal' if parameter in ('CGST_RATE', 'SGST_RATE') else 'text'
            Parameters.objects.update_or_create(
                parameter=parameter,
                defaults={'parameter_data_type': data_type, 'value': value},
            )
        self.category = Category.objects.create(name='Electric Scooters')
        self.product = Product.objects.create(name='Surya Model A', category=self.category)
        self.color = Color.objects.create(name='Blue')
        self.payment = PaymentMode.objects.create(name='Cash')
        self.sale = Sale.objects.create(
            customer_name='Test Customer',
            mobile_number='9999999999',
            email_id='test@example.com',
            address_line_1='Main Road',
            address_line_2='',
            city='Madathukulam',
            district='Tiruppur',
            state='Tamil Nadu',
            pin_code='642113',
            category=self.category,
            product=self.product,
            color=self.color,
            chassis_number='CHASSIS-1',
            vin_number='VIN-1',
            bin_number='BIN-1',
            mcu_number='MCU-1',
            motor_number='MOTOR-1',
            charger_number='CHARGER-1',
            price='75000',
            quantity=1,
            discount='1000',
            payment_mode=self.payment,
        )

    def test_invoice_detail_is_printable_and_shows_banner(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('invoice_detail', args=[self.sale.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(self.sale.invoice_number.startswith('FY'))
        self.assertRegex(self.sale.invoice_number, r'^FY\d{4}-\d{2}/\d{5}$')
        self.assertContains(response, 'printInvoice()')
        self.assertContains(response, 'createElement(\'iframe\')')
        self.assertContains(response, 'Print Invoice')
        self.assertContains(response, 'banner.jpg')
        self.assertContains(response, 'Test Customer')
        self.assertContains(response, '74000.00')
        self.assertContains(response, '87320.00')
