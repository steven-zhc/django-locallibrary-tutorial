---
name: book
description: Makes one book with the given title, by the given author, in the given genre, so it shows in the catalog's book list; use when a use case needs a book to exist.
params:
  title: the book's title, e.g. Foundation
  first_name: the first name of the book's author, e.g. Isaac
  family_name: the family name of the book's author, e.g. Asimov
  genre: the name of the book's genre, e.g. Science Fiction
needs: [author, genre]
run: "{run:dir}/venv/bin/python make.py"
taken-if: "{run:dir}/venv/bin/python taken.py"
---

This makes the book through Django's ORM, with the app's own virtualenv and database: `make.py` creates it and
`taken.py` says whether a book with that title, by that author, in that genre is there. Both read the params from the
environment and print one JSON line, through `../lib/answer.py`, which sets Django up and turns any failure into
`is_error`.

Why not the API: the only way the app creates a book over HTTP is `/catalog/book/create/`. That needs a signed-in user
with the `catalog.add_book` permission. The app has no sign-up page, so a fresh environment has no such user, and only
the CLI can make one. Creating the book straight from the ORM is the smaller step.

The author and the genre are made by the `author` and `genre` seeds, which run first. If either is absent, `run:`
answers `is_error` naming the seed to run; it never makes them. The book needs a summary and a unique 13-character
ISBN, which the params do not give, so `make.py` makes a summary from the title and a random 13-digit ISBN.

A book is told apart by its title, author and genre, so this seed has no `repeats:`; the copies of a book are the
`bookinstance` seed's.
