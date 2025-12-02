from django.shortcuts import render, redirect
from .models import Message, FAQ, Project,About
from .forms import MessageForm


def home(request):
    return render(request, 'home.html')


def contact(request):
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()       
            return redirect("contact")   
    else:
        form = MessageForm()   

    return render(request, 'contact.html', {'form': form})


def faq(request):
    faqs = FAQ.objects.all()
    return render(request, 'faq.html', {'faqs': faqs})


def about(request):
    about_info = About.objects.first()

    return render(request, 'about.html', {
        'about_info': about_info
    })




def projects(request):
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})



# Create your views here.
