from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'publication_year', 'isbn']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Убираем required у всех полей
        for field_name, field in self.fields.items():
            field.required = False
