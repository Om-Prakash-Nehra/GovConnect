from django import forms
from .models import Idea, IdeaComment


class IdeaForm(forms.ModelForm):
    title = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={'placeholder': 'Enter a clear and concise title'})
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 6,
            'placeholder': 'Describe your idea in detail...'
        })
    )

    class Meta:
        model = Idea
        fields = ['title', 'description', 'document']
        widgets = {
            'document': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx,.txt'})
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title.strip()) < 5:
            raise forms.ValidationError("Title must be at least 5 characters long.")
        return title

    def clean_description(self):
        description = self.cleaned_data.get('description')
        if len(description.strip()) < 20:
            raise forms.ValidationError("Description must be at least 20 characters long.")
        return description


class IdeaCommentForm(forms.ModelForm):
    comment = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'Add your comment here...'
        })
    )

    class Meta:
        model = IdeaComment
        fields = ['comment']

    def clean_comment(self):
        comment = self.cleaned_data.get('comment')
        if len(comment.strip()) < 2:
            raise forms.ValidationError("Comment must be at least 2 characters long.")
        return comment