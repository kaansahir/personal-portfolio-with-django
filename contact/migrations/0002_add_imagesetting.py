from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('contact', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='ImageSetting',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(
                    max_length=254,
                    default='',
                    blank=True,
                    verbose_name='Name',
                    help_text='This is variable of the setting.',
                )),
                ('description', models.CharField(
                    max_length=254,
                    default='',
                    blank=True,
                    verbose_name='Description',
                    help_text='',
                )),
                ('file', models.ImageField(
                    upload_to='images/',
                    default='',
                    blank=True,
                    verbose_name='Image',
                    help_text='',
                )),
            ],
            options={
                'verbose_name': 'Image Setting',
                'verbose_name_plural': 'Image Settings',
                'ordering': ('name',),
            },
        ),
    ]
