from django import forms
from .models import Resume, JobDescription

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['title', 'content']

class JobDescriptionForm(forms.ModelForm):
    class Meta:
        model = JobDescription
        fields = ['role', 'description']
