from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('seb01', '0005_dynamic_parameters'),
    ]

    operations = [
        migrations.AlterField(
            model_name='parameters',
            name='value',
            field=models.TextField(blank=True),
        ),
    ]
