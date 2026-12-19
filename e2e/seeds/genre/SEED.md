---
name: genre
description: Makes one book genre with the given name, so it shows on the catalog's genre list and can be given to books; use when a use case needs a genre to exist.
params:
  genre: the genre's name, e.g. Science Fiction (names are unique, ignoring case)
needs: []
run: "{run:dir}/venv/bin/python make.py"
taken-if: "{run:dir}/venv/bin/python taken.py"
---

This makes the genre through Django's ORM, with the app's own virtualenv and database: `make.py` creates it and
`taken.py` says whether a genre of that name, ignoring case, is there — the model refuses a second one that differs
only in case. Both read the `genre` param from the environment and print one JSON line, through `../lib/answer.py`,
which sets Django up and turns any failure into `is_error`.

Why not the API: the only way the app creates a genre over HTTP is `/catalog/genre/create/`. That needs a signed-in user
with the `catalog.add_genre` permission. The app has no sign-up page, so a fresh environment has no such user, and only
the CLI can make one. Creating the genre straight from the ORM is the smaller step.

A genre is unique by nature, so this seed has no `repeats:`.
