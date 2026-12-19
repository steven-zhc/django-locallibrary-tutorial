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
repeats: imprint
run: "{run:dir}/venv/bin/python make.py"
taken-if: "{run:dir}/venv/bin/python taken.py"
---

This makes the copy through Django's ORM, with the app's own virtualenv and database: `make.py` creates it and
`taken.py` says whether a copy of that book with that imprint, status and due-back date is there. Both read the params
from the environment and print one JSON line, through `../lib/answer.py`, which sets Django up and turns any failure
into `is_error`.

Why not the API: the app creates no copy over HTTP at all (no create view for copies; they are made in the admin site,
which needs a superuser). The app has no sign-up page, so a fresh environment has no such user, and only the CLI can
make one. Creating the copy straight from the ORM is the smaller step.

The book is made by the `book` seed, which runs first. If it is absent, `run:` answers `is_error` naming the seed to
run; it never makes the book. Several copies of one book, even with the same status, are normal, so the copy is told
apart by its `imprint` (`repeats: imprint`): each imprint is one copy. `status` is read as a label or a code, ignoring
case. `due_back` is set only when given, and an empty one is a copy with no due-back date. No borrower is set.

A status or a date that no copy can have is refused by `run:` as `is_error`, and answered `taken: false` by
`taken-if:`: it looked, and no copy matches.
