import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))

from answer import NotThere, answer, param  # noqa: E402
import library  # noqa: E402


def taken():
    name = param("genre")
    if not library.genres(name).exists():
        raise NotThere(f"no genre {name}")
    return f"genre {name} is there"


answer("taken-if", taken)
