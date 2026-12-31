import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('seb01', '0006_alter_parameters_value'),
    ]

    operations = [
        migrations.CreateModel(
            name='Vehicle',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('chassis_number', models.CharField(max_length=100, unique=True)),
                ('vin_number', models.CharField(max_length=100)),
                ('bin_number', models.CharField(max_length=100)),
                ('mcu_number', models.CharField(max_length=100)),
                ('motor_number', models.CharField(max_length=100)),
                ('charger_number', models.CharField(max_length=100)),
                ('purchase_date', models.DateField()),
                ('purchase_price', models.DecimalField(decimal_places=2, max_digits=12, validators=[django.core.validators.MinValueValidator(0)])),
                ('sale_price', models.DecimalField(decimal_places=2, max_digits=12, validators=[django.core.validators.MinValueValidator(0)])),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='vehicles', to='seb01.category')),
                ('color', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='vehicles', to='seb01.color')),
                ('product', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='vehicles', to='seb01.product')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]
