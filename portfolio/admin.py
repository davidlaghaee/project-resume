from django.contrib import admin
from .models import Profile,Skill,Experience,Project,ContactMessage,Service

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name' , 'title' , 'email' , 'phone' , 'freelance']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name' , 'percentage']

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title' , 'company' , 'start_date' , 'end_date']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = [ 'title' , 'icon' , 'order']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title' , 'link' , 'order']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name' , 'email' , 'subject' , 'created_at']
    readonly_fields = ['name' , 'email' , 'subject' , 'message' , 'created_at']
