# Example cases

## UC1: A book with some copies available says how many
- given: bookinstance —— a copy of the book Foundation by Isaac Asimov (genre Science Fiction), imprint "Gnome Press 1951", status Available.
- given: bookinstance —— a second copy of Foundation by Isaac Asimov (genre Science Fiction), imprint "Panther 1960", status Available.
- given: bookinstance —— a third copy of Foundation by Isaac Asimov (genre Science Fiction), imprint "Bantam 1991", status On loan, due back 2027-02-01.
- Open /.
- Click the link to the list of all books.
- Click the title "Foundation" in the list of books.
- Check that the page says "2 of 3 copies available".
- Check that the page does not say "Next one back".
- Look at the page: is the line "2 of 3 copies available" above the heading "Copies" and the list of copies?

## UC2: A book with every copy on loan says when the first is back
- given: bookinstance —— a copy of the book Dune by Frank Herbert (genre Science Fiction), imprint "Chilton 1965", status On loan, due back 2027-03-01.
- given: bookinstance —— a second copy of Dune by Frank Herbert (genre Science Fiction), imprint "Ace 1990", status On loan, due back 2027-02-01.
- Open /.
- Click the link to the list of all books.
- Click the title "Dune" in the list of books.
- Check that the page says "0 of 2 copies available".
- Check that the page says "Next one back: February 1, 2027".
- Check that the page does not say "Next one back: March 1, 2027".
- Look at the page: are the lines "0 of 2 copies available" and "Next one back" above the heading "Copies" and the list of copies?
