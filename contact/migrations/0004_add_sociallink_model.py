
from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('contact', '0003_add_timestamps_to_imagesetting'),
    ]

    operations = [
        migrations.CreateModel(
            name='SocialLink',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=50, verbose_name='Platform Adı')),
                ('icon', models.CharField(max_length=50, verbose_name='Icon Sınıfı', help_text='FontAwesome sınıfı giriniz (örnek: fab fa-linkedin)')),
                ('url', models.URLField(verbose_name='Bağlantı Adresi')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Sıra')),
            ],
            options={
                'verbose_name': 'Sosyal Medya Bağlantısı',
                'verbose_name_plural': 'Sosyal Medya Bağlantıları',
                'ordering': ['order'],
            },
        ),
    ]
