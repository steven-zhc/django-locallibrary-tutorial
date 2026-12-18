---
ticket: 1
title: A book's page says how many of its copies are available, and when none
  is, when the first is back
kind: feature
mode: spec
attempts: 1
spend:
  reported: 1.749796
  estimated: 0
  unpriced: 2
files:
  - catalog/templates/catalog/book_detail.html
  - catalog/tests/test_views.py
  - catalog/views.py
  - tickets/1/cases.md
  - tickets/1/cases.steps.json
  - tickets/1/design.md
landed: 2026-12-18
domain:
  - Book
  - BookInstance (copy)
  - LoanStatus
  - BookDetailView
  - Book detail page
summary: The book detail page now shows how many of a book's copies are
  available (e.g. "2 of 3 copies available") above the copies list, and when
  none are available, the date the first on-loan copy is due back, formatted as
  "February 1, 2027". The count uses only copies with status Available; the
  next-back date is the earliest non-null due_back among on-loan copies, never
  today's date, and the line is omitted for books with no copies.
---

# #1 A book's page says how many of its copies are available, and when none is, when the first is back

- [design.md](design.md)
- [cases.md](cases.md)
