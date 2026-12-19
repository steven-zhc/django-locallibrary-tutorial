"""The rows the seeds look up, shared so that a seed's `run:` and the `taken-if:` of the seed under it agree.

Each function is called inside `answer()`'s body, after Django is set up, so the models import there.
"""

import datetime


def authors(first_name, family_name):
    from catalog.models import Author
    # The model keeps the family name in `last_name`.
    return Author.objects.filter(first_name=first_name, last_name=family_name)


def genres(name):
    from catalog.models import Genre
    # Genre names are unique ignoring case (the model's genre_name_case_insensitive_unique).
    return Genre.objects.filter(name__iexact=name)


def books(title, first_name, family_name, genre):
    from catalog.models import Book
    return Book.objects.filter(
        title=title,
        author__first_name=first_name,
        author__last_name=family_name,
        genre__name__iexact=genre,
    ).distinct()


def status_code(status):
    """The copy status code for a label or a code (ignoring case), or None for anything else."""
    from catalog.models import BookInstance
    s = status.strip().lower()
    for code, label in BookInstance.LoanStatus.choices:
        if s in (code, str(label).lower()):
            return code
    return None


def due_date(due_back):
    """The date `due_back` names as YYYY-MM-DD, None when it is not given; ValueError when it is not a date."""
    return datetime.date.fromisoformat(due_back) if due_back else None


def book_text(title, first_name, family_name, genre):
    return f'"{title}" by {first_name} {family_name} in {genre}'
