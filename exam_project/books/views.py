from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.core.exceptions import ValidationError
from .models import Book
from .forms import BookForm


def health_check(request):
    return JsonResponse({'status': 'ok'})


def book_list(request):
    books = Book.objects.all().order_by('-created_at')
    return render(request, 'books/book_list.html', {'books': books})


def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = Book(
                title=form.cleaned_data['title'],
                author=form.cleaned_data['author'],
                publication_year=form.cleaned_data['publication_year'],
                isbn=form.cleaned_data['isbn']
            )
            try:
                book.full_clean()
                book.save()
                return redirect('book_list')
            except ValidationError as e:
                for field, errors in e.message_dict.items():
                    for error in errors:
                        form.add_error(field, error)
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form, 'book': None})


def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book.title = form.cleaned_data['title']
            book.author = form.cleaned_data['author']
            book.publication_year = form.cleaned_data['publication_year']
            book.isbn = form.cleaned_data['isbn']
            try:
                book.full_clean()
                book.save()
                return redirect('book_list')
            except ValidationError as e:
                for field, errors in e.message_dict.items():
                    for error in errors:
                        form.add_error(field, error)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form, 'book': book})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'books/book_confirm_delete.html', {'book': book})
