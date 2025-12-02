from django import forms
from .models import Message

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["name", "email", "message"]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'border p-2 w-full rounded',
                'placeholder': 'Enter your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'border p-2 w-full rounded',
                'placeholder': 'Enter your email'
            }),
            'message': forms.Textarea(attrs={
                'class': 'border p-2 w-full h-32 rounded',
                'placeholder': 'Your message...'
            }),
        }
