from django import forms
from .models import Advert

class AdvertForm(forms.ModelForm):
    """
    Форма создания и редактирования поста
    """
    class Meta:
        model = Advert
        fields = ('title', 'text', 'category', 'tags', 'image1', 'image2', 'image3')
        widgets = {
            'text': forms.Textarea(attrs={'rows':8}),
            'tags': forms.CheckboxSelectMultiple(),
        }
