from django.contrib import admin
from contact.models import GeneralSetting, ImageSetting, SocialLink, Experience, Education,Skill,WorkflowSkill


@admin.register(GeneralSetting)
class GeneralSettingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'parameter', 'updated_date', 'created_date')
    search_fields = ['name', 'description', 'parameter']
    list_editable = ['description', 'parameter']

    class Meta:
        model = GeneralSetting


@admin.register(ImageSetting)
class ImageSettingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'file')
    search_fields = ['name', 'description', 'file']
    list_editable = ['description', 'file']

    class Meta:
        model = ImageSetting


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'url', 'icon', 'order')
    list_editable = ('url', 'icon', 'order')


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'start_date', 'end_date', 'order')
    list_editable = ('order',)
    ordering = ('order',)



@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("school", "degree", "start_date", "end_date", "order")
    search_fields = ("school", "degree")
    list_editable = ("start_date", "end_date", "order")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category","icon_class", "order")
    list_editable = ("category","icon_class", "order")
    search_fields = ("name", "category")
    ordering = ("order",)


@admin.register(WorkflowSkill)
class WorkflowSkillAdmin(admin.ModelAdmin):
    list_display = ("description", "order")
    list_editable = ("order",)
    search_fields = ("description",)
    ordering = ("order",)

from .models import ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email","message", "sent_at")
    search_fields = ("name", "email", "message")
