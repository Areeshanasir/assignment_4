import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from library.models import Author
from django.db.models import Count

# Retrieve all authors with their book counts
authors = Author.objects.annotate(
    total_books=Count('books')
)

print("Authors and Their Book Counts")
print("--------------------------------")

for author in authors:
    print(f"Author: {author.name}")
    print(f"Country: {author.country}")
    print(f"Number of Books: {author.total_books}")
    print("--------------------------------")