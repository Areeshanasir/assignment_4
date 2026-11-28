import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from library.models import Book

# Enter the book ID
book_id = 1

# Retrieve a specific book
try:
    book = Book.objects.get(pk=book_id)

    print("Book Details")
    print("------------")
    print(f"ID: {book.id}")
    print(f"Title: {book.title}")
    print(f"Author: {book.author}")
    print(f"Published Date: {book.published_date}")
    print(f"ISBN: {book.isbn}")

except Book.DoesNotExist:
    print("Book not found!")