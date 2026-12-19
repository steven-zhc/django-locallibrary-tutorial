import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import NotThere, answer, param  # noqa: E402
import library  # noqa: E402


def taken():
    title, first, family, genre = param("title"), param("first_name"), param("family_name"), param("genre")
    text = library.book_text(title, first, family, genre)
    if not library.books(title, first, family, genre).exists():
        raise NotThere(f"no book {text}")
    return f"book {text} is there"


answer("taken-if", taken)
