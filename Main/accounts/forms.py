from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    organization = forms.CharField(max_length=150, required=False, help_text="Your company or organization name")
    position = forms.CharField(max_length=100, required=False, help_text="Your job title or position")
    profile_photo = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'organization', 'position', 'profile_photo', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user