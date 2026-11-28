import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from library.models import Book

# Retrieve all books
books = Book.objects.all()

# Display all books
print("List of All Books")
print("-----------------")

for book in books:
    print(f"ID: {book.id}")
    print(f"Title: {book.title}")
    print(f"Author: {book.author}")
    print(f"Published Date: {book.published_date}")
    print(f"ISBN: {book.isbn}")
    print("-----------------")