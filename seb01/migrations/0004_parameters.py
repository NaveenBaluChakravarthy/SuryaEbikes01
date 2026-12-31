import django.core.validators
from django.db import migrations, models


def create_parameters(apps, schema_editor):
    Parameters = apps.get_model('seb01', 'Parameters')
    Parameters.objects.update_or_create(
        pk=1,
        defaults={
            'cgst_rate': 0,
            'sgst_rate': 0,
            'bank_name': '',
            'account_name': '',
            'account_number': '',
            'ifsc_code': '',
            'branch_name': '',
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('seb01', '0003_alter_category_options_alter_color_options_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='Parameters',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('sgst_rate', models.DecimalField(decimal_places=2, default=0, max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='SGST Rate (%)')),
                ('cgst_rate', models.DecimalField(decimal_places=2, default=0, max_digits=5, validators=[django.core.validators.MinValueValidator(0)], verbose_name='CGST Rate (%)')),
                ('bank_name', models.CharField(blank=True, max_length=150)),
                ('account_name', models.CharField(blank=True, max_length=150)),
                ('account_number', models.CharField(blank=True, max_length=50)),
                ('ifsc_code', models.CharField(blank=True, max_length=20)),
                ('branch_name', models.CharField(blank=True, max_length=150)),
            ],
            options={
                'verbose_name': 'Parameter',
                'verbose_name_plural': 'Parameters',
            },
        ),
        migrations.RunPython(create_parameters, migrations.RunPython.noop),
    ]
