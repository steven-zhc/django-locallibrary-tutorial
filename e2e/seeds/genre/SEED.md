---
name: genre
description: Makes one book genre with the given name, so it shows on the catalog's genre list and can be given to books; use when a use case needs a genre to exist.
params:
  genre: the genre's name, e.g. Science Fiction (names are unique, ignoring case)
needs: []
---

This creates the genre with Django's own `manage.py shell`, using the app's virtualenv and database.

Why not the API: the only way the app creates a genre over HTTP is `/catalog/genre/create/`. That needs a signed-in user
with the `catalog.add_genre` permission. The app has no sign-up page, so a fresh environment has no such user, and only
the CLI can make one. Creating the genre straight from the CLI is the smaller step.

`manage.py` sits at the application's root, three directories above this seed's directory, so each command first
changes into it. Create the genre. Its name comes from the `genre` environment variable:

```sh
(cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os; from catalog.models import Genre; Genre.objects.create(name=os.environ['genre'])")
```

taken-if: (cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os, sys; from catalog.models import Genre; sys.exit(0 if Genre.objects.filter(name__iexact=os.environ['genre']).exists() else 1)") && test -n "$genre"
