from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('contact/', views.contact, name="contact"),
    path('faq/', views.faq, name="faq"),
    path('About/', views.about, name="about"),
    path('projects/', views.projects, name="projects"),
]