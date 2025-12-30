from django.contrib import admin
from .models import Company, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'owner', 'created_at')
    search_fields = ('name', 'location')
    filter_horizontal = ('skills',)
