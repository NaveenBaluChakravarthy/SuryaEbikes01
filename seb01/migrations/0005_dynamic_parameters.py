from django.db import migrations, models


def migrate_parameters(apps, schema_editor):
    Parameters = apps.get_model('seb01', 'Parameters')
    old = Parameters.objects.first()

    values = [
        ('CGST_RATE', 'decimal', str(old.cgst_rate if old else 0)),
        ('SGST_RATE', 'decimal', str(old.sgst_rate if old else 0)),
        ('BANK_NAME', 'text', old.bank_name if old else ''),
        ('ACCOUNT_NAME', 'text', old.account_name if old else ''),
        ('ACCOUNT_NUMBER', 'text', old.account_number if old else ''),
        ('IFSC_CODE', 'text', old.ifsc_code if old else ''),
        ('BRANCH_NAME', 'text', old.branch_name if old else ''),
    ]

    for parameter, data_type, value in values:
        Parameters.objects.update_or_create(
            parameter=parameter,
            defaults={
                'parameter_data_type': data_type,
                'value': value,
            },
        )


class Migration(migrations.Migration):

    dependencies = [
        ('seb01', '0004_parameters'),
    ]

    operations = [
        migrations.AddField(
            model_name='parameters',
            name='parameter',
            field=models.CharField(default='CGST_RATE', max_length=150, unique=True),
        ),
        migrations.AddField(
            model_name='parameters',
            name='parameter_data_type',
            field=models.CharField(
                choices=[
                    ('text', 'Text'),
                    ('integer', 'Integer'),
                    ('decimal', 'Decimal'),
                    ('boolean', 'Boolean'),
                ],
                default='text',
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name='parameters',
            name='value',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.RunPython(migrate_parameters, migrations.RunPython.noop),
        migrations.RemoveField(model_name='parameters', name='sgst_rate'),
        migrations.RemoveField(model_name='parameters', name='cgst_rate'),
        migrations.RemoveField(model_name='parameters', name='bank_name'),
        migrations.RemoveField(model_name='parameters', name='account_name'),
        migrations.RemoveField(model_name='parameters', name='account_number'),
        migrations.RemoveField(model_name='parameters', name='ifsc_code'),
        migrations.RemoveField(model_name='parameters', name='branch_name'),
        migrations.AlterField(
            model_name='parameters',
            name='parameter',
            field=models.CharField(max_length=150, unique=True),
        ),
    ]
