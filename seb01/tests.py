from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Category, Color, Parameters, PaymentMode, Product, Sale, Vehicle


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

    def test_vehicle_chassis_number_is_unique(self):
        Vehicle.objects.create(
            category=self.category,
            product=self.product,
            color=self.color,
            chassis_number='UNIQUE-CHASSIS',
            vin_number='VIN',
            bin_number='BIN',
            mcu_number='MCU',
            motor_number='MOTOR',
            charger_number='CHARGER',
            purchase_date='2026-12-31',
            purchase_price='65000',
            sale_price='75000',
        )
        with transaction.atomic():
            with self.assertRaises(IntegrityError):
                Vehicle.objects.create(
                    category=self.category,
                    product=self.product,
                    color=self.color,
                    chassis_number='UNIQUE-CHASSIS',
                    vin_number='VIN-2',
                    bin_number='BIN-2',
                    mcu_number='MCU-2',
                    motor_number='MOTOR-2',
                    charger_number='CHARGER-2',
                    purchase_date='2026-12-31',
                    purchase_price='65000',
                    sale_price='75000',
                )

    def test_vehicle_can_be_deleted(self):
        vehicle = Vehicle.objects.create(
            category=self.category,
            product=self.product,
            color=self.color,
            chassis_number='DELETE-CHASSIS',
            vin_number='DELETE-VIN',
            bin_number='DELETE-BIN',
            mcu_number='DELETE-MCU',
            motor_number='DELETE-MOTOR',
            charger_number='DELETE-CHARGER',
            purchase_date='2026-12-31',
            purchase_price='65000',
            sale_price='75000',
        )
        self.client.force_login(self.user)

        response = self.client.post(reverse('vehicle_delete', args=[vehicle.pk]))

        self.assertRedirects(response, reverse('vehicle_list'))
        self.assertFalse(Vehicle.objects.filter(pk=vehicle.pk).exists())

    def test_vehicle_lookup_populates_invoice_fields(self):
        vehicle = Vehicle.objects.create(
            category=self.category,
            product=self.product,
            color=self.color,
            chassis_number='LOOKUP-CHASSIS',
            vin_number='LOOKUP-VIN',
            bin_number='LOOKUP-BIN',
            mcu_number='LOOKUP-MCU',
            motor_number='LOOKUP-MOTOR',
            charger_number='LOOKUP-CHARGER',
            purchase_date='2026-12-31',
            purchase_price='65000',
            sale_price='80000',
        )
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('vehicle_lookup'),
            {'chassis': vehicle.chassis_number},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['found'])
        self.assertEqual(response.json()['vin_number'], 'LOOKUP-VIN')
        self.assertEqual(response.json()['sale_price'], '80000.00')
