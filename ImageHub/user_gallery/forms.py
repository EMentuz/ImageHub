from django import forms
from app.models import ImageModel


class EditImageForm(forms.ModelForm):
    class Meta:
        model = ImageModel
        fields = ['name', 'description', 'category']
