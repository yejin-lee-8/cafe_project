from django import forms
from .models import Cafe, Review

class CafeForm(forms.ModelForm):
    class Meta:
        model = Cafe
        fields = ['name', 'signature_menu', 'description']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['author', 'text']
