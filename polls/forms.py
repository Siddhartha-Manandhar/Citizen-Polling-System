from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Comment, Poll, PollOption, Leader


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
    Form for adding comments or replies to polls.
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


class PollCreationForm(forms.ModelForm):
    """
    Form for users to create their own polls with optional image and leader tagging.
    """
    tagged_leaders = forms.ModelMultipleChoiceField(
        queryset=Leader.objects.all().order_by('name'),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label='Tag Political Leaders (Optional)',
        help_text='Select leaders related to this poll'
    )
    
    option1 = forms.CharField(
        max_length=200,
        required=True,
        label='Option 1',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter first option'})
    )
    option2 = forms.CharField(
        max_length=200,
        required=True,
        label='Option 2',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter second option'})
    )
    option3 = forms.CharField(
        max_length=200,
        required=False,
        label='Option 3 (optional)',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter third option'})
    )
    option4 = forms.CharField(
        max_length=200,
        required=False,
        label='Option 4 (optional)',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter fourth option'})
    )
    option5 = forms.CharField(
        max_length=200,
        required=False,
        label='Option 5 (optional)',
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter fifth option'})
    )

    class Meta:
        model = Poll
        fields = ['title', 'description', 'image', 'tagged_leaders']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter poll title'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Describe your poll', 'rows': 4}),
            'image': forms.FileInput(attrs={'class': 'form-input', 'accept': 'image/*'}),
        }
