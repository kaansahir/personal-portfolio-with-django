from django.db import models

class AbstractModel(models.Model):
    updated_date = models.DateTimeField(auto_now=True, blank=True, verbose_name='Updated Date')
    created_date = models.DateTimeField(auto_now_add=True, blank=True, verbose_name='Created Date')

    class Meta:
        abstract = True


class GeneralSetting(AbstractModel):
    name = models.CharField(max_length=254, default='', blank=True, verbose_name='Name',help_text='This is variable of the setting.')
    parameter = models.CharField(max_length=255, default='', blank=True, verbose_name="Parameter", help_text="")
    description = models.CharField(max_length=255, default='', blank=True, verbose_name="Description", help_text="")


    def __str__(self):
        return f"General Setting: {self.name}"

    class Meta:
        verbose_name = 'General Setting'
        verbose_name_plural = 'General Settings'
        ordering = ('name',)


class ImageSetting(AbstractModel):
    name = models.CharField(max_length=254, default='', blank=True, verbose_name='Name', help_text='This is variable of the setting.')
    description = models.CharField(max_length=254, default='', blank=True, verbose_name='Description', help_text='')
    file = models.ImageField(upload_to='images/', default='', blank=True, verbose_name='Image', help_text='')

    def __str__(self):
        return f"Image Setting: {self.name}"

    class Meta:
        verbose_name = 'Image Setting'
        verbose_name_plural = 'Image Settings'
        ordering = ('name',)


class SocialLink(models.Model):
    name = models.CharField(max_length=50, verbose_name='Platform Adı')
    icon = models.CharField(max_length=50, verbose_name='Icon Sınıfı', help_text='FontAwesome sınıfı giriniz (örnek: fab fa-linkedin)')
    url = models.URLField(verbose_name='Bağlantı Adresi')
    order = models.PositiveIntegerField(default=0, verbose_name='Sıra')

    class Meta:
        verbose_name = 'Sosyal Medya Bağlantısı'
        verbose_name_plural = 'Sosyal Medya Bağlantıları'
        ordering = ['order']

    def __str__(self):
        return self.name


class Experience(models.Model):
    title = models.CharField(max_length=100, verbose_name='Title')
    company = models.CharField(max_length=100, verbose_name='Kurum')
    description = models.TextField(verbose_name='Açıklama')
    start_date = models.CharField(max_length=50, verbose_name='Başlangıç Tarihi')
    end_date = models.CharField(max_length=50, verbose_name='Bitiş Tarihi', blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name='Sıra')

    class Meta:
        verbose_name = 'Deneyim'
        verbose_name_plural = 'Deneyimler'
        ordering = ['order']

    def __str__(self):
        return f"{self.title} - {self.company}"


class Education(models.Model):
    school = models.CharField(max_length=255, verbose_name="School Name")
    degree = models.CharField(max_length=255, verbose_name="Degree / Program")
    description = models.TextField(blank=True, verbose_name="Description (e.g., GPA)")
    start_date = models.CharField(max_length=100, verbose_name="Start Date")
    end_date = models.CharField(max_length=100, verbose_name="End Date")
    order = models.PositiveIntegerField(default=0, verbose_name="Order")

    class Meta:
        verbose_name = "Education"
        verbose_name_plural = "Educations"
        ordering = ["order"]

    def __str__(self):
        return f"{self.school} - {self.degree}"


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name="Skill Name")
    category = models.CharField(max_length=100, verbose_name="Category")
    icon_class = models.CharField(max_length=100, verbose_name="Icon Class", help_text="FontAwesome sınıfı (örnek: fab fa-html5)")
    order = models.PositiveIntegerField(default=0, verbose_name="Order")

    class Meta:
        verbose_name = "Skill"
        verbose_name_plural = "Skills"
        ordering = ["order"]

    def __str__(self):
        return f"{self.name} ({self.category})"


class WorkflowSkill(models.Model):
    description = models.CharField(max_length=255, verbose_name="Workflow Description")
    order = models.PositiveIntegerField(default=0, verbose_name="Order")

    class Meta:
        verbose_name = "Workflow Skill"
        verbose_name_plural = "Workflow Skills"
        ordering = ["order"]

    def __str__(self):
        return self.description

class ContactMessage(models.Model):
    name = models.CharField(max_length=100, verbose_name="Your Name")
    email = models.EmailField(verbose_name="Your Email")
    message = models.TextField(verbose_name="Your Message")
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.name} - {self.email}"