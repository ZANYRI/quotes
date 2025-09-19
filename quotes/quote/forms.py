from django import forms
from .models import Quote, Source

class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote 
        fields = ['text', 'source', 'weight'] 

class SourceForm(forms.ModelForm):
    class Meta:
        model = Source
        fields = ['name', 'type']