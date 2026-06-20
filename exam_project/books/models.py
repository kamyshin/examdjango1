from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название книги')
    author = models.CharField(max_length=150, verbose_name='Автор')
    publication_year = models.IntegerField(verbose_name='Год публикации')
    isbn = models.CharField(max_length=20, unique=True, verbose_name='ISBN')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'{self.title} - {self.author}'

    def clean(self):
        if not self.title or self.title.strip() == '':
            raise ValidationError({'title': 'Название книги не может быть пустым.'})
        if not self.author or self.author.strip() == '':
            raise ValidationError({'author': 'Автор не может быть пустым.'})
        if self.publication_year is None:
            raise ValidationError({'publication_year': 'Год публикации обязателен.'})
        if self.publication_year <= 0:
            raise ValidationError({'publication_year': 'Год публикации должен быть больше 0.'})
        if self.publication_year > timezone.now().year:
            raise ValidationError({'publication_year': f'Год не может быть больше {timezone.now().year}.'})
        if not self.isbn or self.isbn.strip() == '':
            raise ValidationError({'isbn': 'ISBN не может быть пустым.'})
        if Book.objects.filter(isbn=self.isbn).exclude(pk=self.pk).exists():
            raise ValidationError({'isbn': 'Книга с таким ISBN уже существует.'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
