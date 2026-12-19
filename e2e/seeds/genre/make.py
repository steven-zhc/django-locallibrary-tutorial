import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import answer, param  # noqa: E402


def make():
    from catalog.models import Genre
    name = param("genre")
    g = Genre.objects.create(name=name)
    return f"made genre {name} (id {g.id})"


answer("run", make)
