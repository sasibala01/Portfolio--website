from django.shortcuts import render, redirect
from .models import Skill, Project
from .forms import ContactForm

def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()[:3]
    return render(request, 'home.html', {'skills': skills, 'projects': projects})

def about(request):
    return render(request, 'about.html')

def projects(request):
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})
