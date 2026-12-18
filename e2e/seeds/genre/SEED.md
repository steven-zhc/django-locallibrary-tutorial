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

Create the genre. Its name comes from the `genre` environment variable:

```sh
{run:dir}/venv/bin/python manage.py shell -c "import os; from catalog.models import Genre; Genre.objects.create(name=os.environ['genre'])"
```

> Note: `lingtai verify init` tried this seed and it did not take. Check it before relying on it.

taken-if: {run:dir}/venv/bin/python manage.py shell -c "from catalog.models import Genre; print('\n'.join(Genre.objects.values_list('name', flat=True)))" | grep -qixF "$genre"
