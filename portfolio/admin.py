from django.contrib import admin
from .models import Message, FAQ, Project, About



@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email')
    ordering = ('-created_at',)
    list_display_links = ('name', 'email')



@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question',)
    search_fields = ('question',)
    list_display_links = ('question',)



@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_display_links = ('name',)



@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')  
    search_fields = ('title',)
    list_display_links = ('title',)
    ordering = ('-created_at',)



# Register your models here.
