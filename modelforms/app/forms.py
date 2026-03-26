from django import forms
from app.models import *

class Topicform(forms.ModelForm):
    class Meta:
        model=Topic
        fields='__all__'


class Webpageform(forms.ModelForm):
    class Meta:
        model=Webpage
        fields=['topic_name','name','url','email']
        # exclude=['email']
        widgets={'topic_name':forms.RadioSelect()}
        help_texts={'name':'only alphabets allowed'}
        labels:{'name':'Webpage Name'}