from django.shortcuts import render,redirect
from django.contrib import messages

from contact.models import GeneralSetting,ImageSetting,SocialLink,Experience,Education,Skill,WorkflowSkill
from contact.forms import ContactMessageForm




def index(request):
    site_title = GeneralSetting.objects.get(name='site_title').parameter
    site_keywords = GeneralSetting.objects.get(name='site_keywords').parameter
    first_name = GeneralSetting.objects.get(name='first_name').parameter
    last_name = GeneralSetting.objects.get(name='last_name').parameter
    location = GeneralSetting.objects.get(name='location').parameter
    phone = GeneralSetting.objects.get(name='phone').parameter
    mail = GeneralSetting.objects.get(name='mail').parameter
    about_me = GeneralSetting.objects.get(name='about_me').parameter

    #interests

    interests = GeneralSetting.objects.get(name='interests').parameter

    # Images
    profile = ImageSetting.objects.get(name='profile').file.url
    site_favicon = ImageSetting.objects.get(name='site_favicon').file.url

    #Social Link
    social_links = SocialLink.objects.all()

    #Experience
    experiences = Experience.objects.all()

    #Education
    educations = Education.objects.all()

    # Skills & Workflow

    skills = Skill.objects.all()
    workflow_skills = WorkflowSkill.objects.all()

    form = ContactMessageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your message has been sent successfully.")
        return redirect(request.path)



    context = {
        'site_title': site_title,
        'site_keywords': site_keywords,
        'first_name': first_name,
        'last_name': last_name,
        'location': location,
        'phone': phone,
        'mail': mail,
        'about_me': about_me,
        'profile': profile,
        'site_favicon': site_favicon,
        'social_links': social_links,
        'experiences': experiences,
        "educations": educations,
        'skills': skills,
        'workflow_skills': workflow_skills,
        'interests': interests,
        'form': form,

    }

    return render(request, 'index.html', context=context)