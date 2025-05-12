from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ( 'contact', '0006_experience'),  # veya son geçerli migration hangisiyse
    ]

    operations = [
        migrations.CreateModel(
            name='Education',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('school', models.CharField(max_length=255, verbose_name="School Name")),
                ('degree', models.CharField(max_length=255, verbose_name="Degree / Program")),
                ('description', models.TextField(blank=True, verbose_name="Description (e.g., GPA)")),
                ('start_date', models.CharField(max_length=100, verbose_name="Start Date")),
                ('end_date', models.CharField(max_length=100, verbose_name="End Date")),
                ('order', models.PositiveIntegerField(default=0, verbose_name="Order")),
            ],
            options={
                'verbose_name': 'Education',
                'verbose_name_plural': 'Educations',
                'ordering': ['order'],
            },
        ),
    ]
