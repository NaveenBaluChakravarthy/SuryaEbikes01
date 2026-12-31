from django.db import migrations, models


def backfill_invoice_numbers(apps, schema_editor):
    Sale = apps.get_model('seb01', 'Sale')
    counters = {}

    for sale in Sale.objects.order_by('created_at', 'pk'):
        invoice_date = sale.created_at
        if invoice_date.month >= 4:
            start_year = invoice_date.year
        else:
            start_year = invoice_date.year - 1
        financial_year = f"{start_year}-{str(start_year + 1)[-2:]}"
        counters[start_year] = counters.get(start_year, 0) + 1
        sale.invoice_number = f"FY{financial_year}/{counters[start_year]:05d}"
        sale.save(update_fields=['invoice_number'])


class Migration(migrations.Migration):

    dependencies = [
        ('seb01', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='sale',
            name='invoice_number',
            field=models.CharField(blank=True, editable=False, max_length=30, unique=True),
        ),
        migrations.RunPython(backfill_invoice_numbers, migrations.RunPython.noop),
    ]
