import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import NotThere, answer, param  # noqa: E402
import library  # noqa: E402


def taken():
    from catalog.models import BookInstance
    title, first, family, genre = param("title"), param("first_name"), param("family_name"), param("genre")
    imprint, status = param("imprint"), param("status")
    due_back = param("due_back", required=False)
    text = library.book_text(title, first, family, genre)
    # A status or a date no copy can have is a copy that is not there: the check looked, and nothing matches.
    code = library.status_code(status)
    if code is None:
        raise NotThere(f"no copy can have status {status!r}")
    try:
        due = library.due_date(due_back)
    except ValueError:
        raise NotThere(f"no copy can be due back on {due_back!r}, which is not a YYYY-MM-DD date")
    copies = BookInstance.objects.filter(
        book__in=library.books(title, first, family, genre), imprint=imprint, status=code, due_back=due
    )
    if not copies.exists():
        raise NotThere(f"no copy of {text} with imprint {imprint}, status {code}, due back {due or 'not set'}")
    return f"a copy of {text} with imprint {imprint}, status {code}, due back {due or 'not set'} is there"


answer("taken-if", taken)
