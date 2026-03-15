from django.contrib import admin
from .models import Project, Experience

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tech_stack', 'github_link', 'date_created')
    search_fields = ('title', 'tech_stack')

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'role')
    search_fields = ('company_name', 'role')
