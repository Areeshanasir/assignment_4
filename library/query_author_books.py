import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from library.models import Author

# Enter the author ID
author_id = 1

try:
    author = Author.objects.get(pk=author_id)

    print("Author Details")
    print("-------------------")
    print(f"ID: {author.id}")
    print(f"Name: {author.name}")
    print(f"Birth Date: {author.birth_date}")
    print(f"Country: {author.country}")

    print("\nBooks Written by This Author:")
    for book in author.books.all():
        print(f"- {book.title}")

except Author.DoesNotExist:
    print("Author not found!")