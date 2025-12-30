from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Comment


class UserRegistrationForm(UserCreationForm):
    """
    Form for user registration with extended fields.
    """
    name = forms.CharField(max_length=200, required=True, widget=forms.TextInput(attrs={
        'class': 'form-input',
        'placeholder': 'Full Name'
    }))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-input',
        'placeholder': 'Email Address'
    }))
    province = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={
        'class': 'form-input',
        'placeholder': 'Province'
    }))
    city = forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={
        'class': 'form-input',
        'placeholder': 'City'
    }))
    
    class Meta:
        model = User
        fields = ('username', 'name', 'email', 'province', 'city', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-input', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-input', 'placeholder': 'Confirm Password'})


class CommentForm(forms.ModelForm):
    """
    Form for adding comments to polls.
    """
    class Meta:
        model = Comment
        fields = ['comment_text']
        widgets = {
            'comment_text': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Share your thoughts on this poll...',
                'rows': 4
            })
        }
        labels = {
            'comment_text': 'Your Comment'
        }
