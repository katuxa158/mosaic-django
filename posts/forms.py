from django import forms
from .models import Post
from .validators import validate_square_image


class PostCreateForm(forms.ModelForm):
    """Форма создания поста"""
    image = forms.ImageField(
        label='Изображение (1:1)',
        validators=[validate_square_image],
        widget=forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'})
    )
    title = forms.CharField(
        label='Заголовок',
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите заголовок'})
    )
    content = forms.CharField(
        label='Описание',
        max_length=256,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Описание поста (максимум 256 символов)',
            'rows': 4
        })
    )

    class Meta:
        model = Post
        fields = ['image', 'title', 'content']