# total_pages shows an empty extra page

With 20 results and 10 per page, the UI shows "Page 1 of 3" and page 3 is
empty. `total_pages(20, 10)` returns 3; it should be 2. Please fix
`total_pages` so it follows its documented rules.
