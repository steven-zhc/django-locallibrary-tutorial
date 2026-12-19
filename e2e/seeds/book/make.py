import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import Refused, answer, param  # noqa: E402
import library  # noqa: E402


def make():
    import random

    from catalog.models import Book
    title, first, family, genre = param("title"), param("first_name"), param("family_name"), param("genre")
    a = library.authors(first, family).first()
    if a is None:
        raise Refused(f"author {first} {family} is not there; run the author seed first")
    g = library.genres(genre).first()
    if g is None:
        raise Refused(f"genre {genre} is not there; run the genre seed first")
    # The params give no summary and no ISBN, which the model requires: the summary is made from the title, and the
    # ISBN is 13 random digits, as it must be unique.
    isbn = "".join(random.choice("0123456789") for _ in range(13))
    b = Book.objects.create(title=title, author=a, summary=f"A book called {title}.", isbn=isbn)
    b.genre.add(g)
    return f"made book {library.book_text(title, first, family, genre)} (id {b.id}, ISBN {isbn})"


answer("run", make)
