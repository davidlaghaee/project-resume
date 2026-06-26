from django.shortcuts import render , redirect , get_list_or_404
from django.http import FileResponse , Http404
from django.contrib import messages
from .models import Profile , Skill , Experience , Project , Service
from .forms import ContactForm
import os


def index(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    experiences = Experience.objects.all()
    projects = Project.objects.all()
    services = Service.objects.all()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
                form.save()
                messages.success(request,'your message has been sent successfuly!')
                return redirect('/#contact')
    else:
        form = ContactForm()


    context = {
        'profile' : profile ,
        'skills': skills,
        'experiences':experiences,
        'projects':projects,
        'form':form,
        'services':services
    }
    return render(request,'index.html',context)

def download_resume(request):
     profile = Profile.objects.first()

     if not profile or not profile.resume_file:
          raise Http404("Resume Not found.")
     
     file_path = profile.resume_file.path

     if not os.path.exists(file_path):
          raise Http404("Resume file not found.")
     
     filename = os.path.basename(file_path)
     response = FileResponse(open(file_path,'rb'),content_type='application/pdf')
     response['Contact-Desposition'] = f'attachment;filename="{filename}"'
     return response