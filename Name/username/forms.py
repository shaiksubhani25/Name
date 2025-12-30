from django import forms
from .models import Transformer, Application


class TransformerForm(forms.ModelForm):
    class Meta:
        model = Transformer
        exclude = ['created_by', 'created_at', 'is_active']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['testapp']
