from django.db import migrations, models
import datetime

class Migration(migrations.Migration):

    dependencies = [
        ('contact', '0002_add_imagesetting'),
    ]

    operations = [
        migrations.AddField(
            model_name='imagesetting',
            name='created_date',
            field=models.DateTimeField(auto_now_add=True, default=datetime.datetime(2025, 1, 1)),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='imagesetting',
            name='updated_date',
            field=models.DateTimeField(auto_now=True, default=datetime.datetime(2025, 1, 1)),
            preserve_default=False,
        ),
    ]
