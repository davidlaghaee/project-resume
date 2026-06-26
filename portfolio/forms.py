from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta : 
        model = ContactMessage
        fields = ['name','email','subject','message']
        widgets = {
            'name' : forms.TextInput(attrs={
                'class' : 'form-field',
                'placeholder' : 'Your Name',
            }),
            'email' : forms.EmailInput(attrs={
                'class':'form-field',
                'placeholder':'Your Email',
            }),
            'subject' : forms.TextInput(attrs={
                'class' : 'form-field',
                'placeholder' : 'subject',
            }),
            'message':forms.Textarea(attrs={
                'class' : 'form-field',
                'placeholder' : 'Your Message',
                'rows':5,
            })
        }