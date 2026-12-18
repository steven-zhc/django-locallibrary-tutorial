Change `BookDetailView` in `catalog/views.py` and `catalog/templates/catalog/book_detail.html`. No model, migration, URL or seed changes. The existing `bookinstance` seed already makes copies in any status with a `due_back`, so both use cases can use it.

**View.** Override `get_context_data` on `BookDetailView` and add three values to the context:
- `copies_total`: the number of the book's copies.
- `copies_available`: the number with status `LoanStatus.AVAILABLE`. Maintenance, reserved and on loan are all not available, so count by `status == AVAILABLE` and nothing else.
- `next_due_back`: the minimum `due_back` among copies where `status == LoanStatus.ON_LOAN` and `due_back` is not null. It is `None` when no such copy exists.

Compute these from the copies queryset with `count()` and `aggregate(Min(...))`, or with a single `aggregate` using filtered `Count` and `Min`. Don't loop in the template.

Only on-loan copies feed `next_due_back`. The template already shows `due_back` for reserved and maintenance copies, but the ticket says "first one on loan". Don't use `today`, and don't fall back to any other copy's date.

**Template.** Put the line directly above `<h4>Copies</h4>` and the list. It reads `{{ copies_available }} of {{ copies_total }} copies available`. When `copies_available` is 0 and `next_due_back` is set, add `Next one back: {{ next_due_back|date:"F j, Y" }}`.

The date format must be explicit. The project uses `LANGUAGE_CODE = 'en-us'` with no `DATE_FORMAT` override, so Django's default would print "Feb. 1, 2027", not "February 1, 2027".

**Edges, decided here:**
- **Book with no copies:** don't render the count line. The page already says "The library has no copies of this book", and "0 of 0 copies available" would repeat it.
- **None available and no usable date:** print the count line and omit "Next one back". This covers every copy in maintenance or reserved, and on-loan copies with a null `due_back`. Never print "None" or a made-up date.
- **Mixed on-loan dates:** `Min` ignores nulls, so a null-dated loan doesn't hide a dated one.
- **"1 of 1 copies available":** keep the wording as in the ticket. Don't add pluralisation rules.

**Tests.** Add cases to `catalog/tests/test_views.py` for both ticket use cases, plus:
- a book whose unavailable copies are all maintenance or reserved, which shows no date;
- a book with no copies, which shows no count line.
