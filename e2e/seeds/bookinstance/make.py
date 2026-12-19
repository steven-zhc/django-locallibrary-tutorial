import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import Refused, answer, param  # noqa: E402
import library  # noqa: E402


def make():
    from catalog.models import BookInstance
    title, first, family, genre = param("title"), param("first_name"), param("family_name"), param("genre")
    imprint, status = param("imprint"), param("status")
    due_back = param("due_back", required=False)
    text = library.book_text(title, first, family, genre)
    code = library.status_code(status)
    if code is None:
        raise Refused(f"unknown status {status!r}: one of Maintenance, On loan, Available, Reserved (or m, o, a, r)")
    try:
        due = library.due_date(due_back)
    except ValueError:
        raise Refused(f"due_back {due_back!r} is not a YYYY-MM-DD date")
    b = library.books(title, first, family, genre).first()
    if b is None:
        raise Refused(f"book {text} is not there; run the book seed first")
    c = BookInstance.objects.create(book=b, imprint=imprint, status=code, due_back=due)
    return f"made a copy of {text}, imprint {imprint}, status {code}, due back {due or 'not set'} (id {c.id})"


answer("run", make)
