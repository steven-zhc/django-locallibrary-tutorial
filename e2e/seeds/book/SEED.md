---
name: book
description: Makes one book with the given title, by the given author, in the given genre, so it shows in the catalog's book list; use when a use case needs a book to exist.
params:
  title: the book's title, e.g. Foundation
  first_name: the first name of the book's author, e.g. Isaac
  family_name: the family name of the book's author, e.g. Asimov
  genre: the name of the book's genre, e.g. Science Fiction
needs: [author, genre]
---

This creates the book with Django's own `manage.py shell`, using the app's virtualenv and database.

Why not the API: the only way the app creates a book over HTTP is `/catalog/book/create/`. That needs a signed-in user
with the `catalog.add_book` permission. The app has no sign-up page, so a fresh environment has no such user, and only
the CLI can make one. Creating the book straight from the CLI is the smaller step.

The author and the genre are made by the `author` and `genre` seeds, which run first. If either is absent, this exits 2
and names it. The book needs a summary and a unique 13-character ISBN, which the params do not give, so the command
makes a summary from the title and a random 13-digit ISBN.

`manage.py` sits at the application's root, three directories above this seed's directory, so the command first
changes into it. Its values come from the `title`, `first_name`, `family_name` and `genre` environment variables:

```sh
(cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "
import os, sys, random
from catalog.models import Author, Genre, Book
a = Author.objects.filter(first_name=os.environ['first_name'], last_name=os.environ['family_name']).first()
if a is None:
    print('missing parent: author'); sys.exit(2)
g = Genre.objects.filter(name__iexact=os.environ['genre']).first()
if g is None:
    print('missing parent: genre'); sys.exit(2)
t = os.environ['title']
b = Book.objects.create(title=t, author=a, summary='A book called ' + t + '.', isbn=''.join(random.choice('0123456789') for _ in range(13)))
b.genre.add(g)
")
```

taken-if: (cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os, sys; from catalog.models import Book; sys.exit(0 if Book.objects.filter(title=os.environ['title'], author__first_name=os.environ['first_name'], author__last_name=os.environ['family_name'], genre__name__iexact=os.environ['genre']).exists() else 1)")
