---
name: author
description: Makes one author with the given first and family name, so it shows on the catalog's author list and can be given to books; use when a use case needs an author to exist.
params:
  first_name: the author's first name, e.g. Isaac
  family_name: the author's family name, e.g. Asimov
needs: []
---

This creates the author with Django's own `manage.py shell`, using the app's virtualenv and database.

Why not the API: the only way the app creates an author over HTTP is `/catalog/author/create/`. That needs a signed-in
user with the `catalog.add_author` permission. The app has no sign-up page, so a fresh environment has no such user,
and only the CLI can make one. Creating the author straight from the CLI is the smaller step.

`manage.py` sits at the application's root, three directories above this seed's directory, so each command first
changes into it. The model stores the family name in `last_name`. Create the author from the `first_name` and `family_name` environment
variables:

```sh
(cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os; from catalog.models import Author; Author.objects.create(first_name=os.environ['first_name'], last_name=os.environ['family_name'])")
```

taken-if: (cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os, sys; from catalog.models import Author; sys.exit(0 if Author.objects.filter(first_name=os.environ['first_name'], last_name=os.environ['family_name']).exists() else 1)")
