---
name: bookinstance
description: Makes one copy of a book with the given imprint and status, and a due-back date when it is on loan, so it shows in the book's copies; use when a use case needs a copy in a given loan state.
params:
  title: the title of the book the copy is of, e.g. Foundation
  first_name: the first name of the book's author, e.g. Isaac
  family_name: the family name of the book's author, e.g. Asimov
  genre: the name of the book's genre, e.g. Science Fiction
  imprint: the copy's imprint, e.g. Gnome Press 1951; it tells apart copies of one book that share a status
  status: the copy's status, one of Maintenance, On loan, Available, Reserved (or the codes m, o, a, r)
  due_back?: the date the copy is due back, as YYYY-MM-DD; given when the copy is on loan
needs: [book]
---

This creates the copy with Django's own `manage.py shell`, using the app's virtualenv and database.

Why not the API: the app creates no copy over HTTP at all (no create view for copies; they are made in the admin site,
which needs a superuser). The app has no sign-up page, so a fresh environment has no such user, and only the CLI can
make one. Creating the copy straight from the CLI is the smaller step.

The book is made by the `book` seed, which runs first. If it is absent, this exits 2 and names it. The copy's imprint comes from the
`imprint` param, so several copies of one book, even with the same status, are told apart by it. `status` is read as a label or a code
(ignoring case); anything else exits 1. `due_back` is set only when given. No borrower is set.

`manage.py` sits at the application's root, three directories above this seed's directory, so the command first
changes into it. Its values come from the `title`, `first_name`, `family_name`, `genre`, `imprint`, `status` and `due_back`
environment variables:

```sh
(cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "
import os, sys, datetime
from catalog.models import Book, BookInstance
b = Book.objects.filter(title=os.environ['title'], author__first_name=os.environ['first_name'], author__last_name=os.environ['family_name'], genre__name__iexact=os.environ['genre']).first()
if b is None:
    print('missing parent: book'); sys.exit(2)
s = os.environ['status'].strip().lower()
codes = {c: c for c, _ in BookInstance.LoanStatus.choices}
labels = {str(l).lower(): c for c, l in BookInstance.LoanStatus.choices}
code = codes.get(s) or labels.get(s)
if code is None:
    print('unknown status: ' + s); sys.exit(1)
d = os.environ.get('due_back', '').strip()
due = datetime.date.fromisoformat(d) if d else None
BookInstance.objects.create(book=b, imprint=os.environ['imprint'], status=code, due_back=due)
")
```

taken-if: (cd ../../.. && {run:dir}/venv/bin/python manage.py shell -c "import os, sys, datetime; from catalog.models import BookInstance; s = os.environ['status'].strip().lower(); m = {c: c for c, _ in BookInstance.LoanStatus.choices}; m.update({str(l).lower(): c for c, l in BookInstance.LoanStatus.choices}); d = os.environ.get('due_back', '').strip(); sys.exit(0 if s in m and BookInstance.objects.filter(book__title=os.environ['title'], book__author__first_name=os.environ['first_name'], book__author__last_name=os.environ['family_name'], book__genre__name__iexact=os.environ['genre'], imprint=os.environ['imprint'], status=m[s], due_back=(datetime.date.fromisoformat(d) if d else None)).exists() else 1)")
