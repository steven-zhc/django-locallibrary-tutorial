---
name: author
description: Makes one author with the given first and family name, so it shows on the catalog's author list and can be given to books; use when a use case needs an author to exist.
params:
  first_name: the author's first name, e.g. Isaac
  family_name: the author's family name, e.g. Asimov
needs: []
run: "{run:dir}/venv/bin/python make.py"
taken-if: "{run:dir}/venv/bin/python taken.py"
---

This makes the author through Django's ORM, with the app's own virtualenv and database: `make.py` creates it and
`taken.py` says whether an author with exactly that first and family name is there. Both read the params from the
environment and print one JSON line, through `../lib/answer.py`, which sets Django up and turns any failure into
`is_error`. The model stores the family name in `last_name`.

Why not the API: the only way the app creates an author over HTTP is `/catalog/author/create/`. That needs a signed-in
user with the `catalog.add_author` permission. The app has no sign-up page, so a fresh environment has no such user,
and only the CLI can make one. Creating the author straight from the ORM is the smaller step.

An author is unique by nature, so this seed has no `repeats:`.
