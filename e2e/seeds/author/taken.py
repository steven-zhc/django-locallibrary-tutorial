import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import NotThere, answer, param  # noqa: E402
import library  # noqa: E402


def taken():
    first, family = param("first_name"), param("family_name")
    if not library.authors(first, family).exists():
        raise NotThere(f"no author {first} {family}")
    return f"author {first} {family} is there"


answer("taken-if", taken)
