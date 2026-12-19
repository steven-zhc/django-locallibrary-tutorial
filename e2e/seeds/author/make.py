import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import answer, param  # noqa: E402


def make():
    from catalog.models import Author
    first, family = param("first_name"), param("family_name")
    a = Author.objects.create(first_name=first, last_name=family)
    return f"made author {first} {family} (id {a.id})"


answer("run", make)
