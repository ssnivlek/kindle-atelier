# Library, covers and automation

**English** · [Português (Brasil)](../LIBRARY.md) · [Home](../../README.md)


## Separate storage from presentation

A library should show books, not every file on the device. Technical folders can remain physically present while being **excluded from the bookshelf**.

Exclude application folders, extensions, installation packages, screenshots and screensavers from indexing. Python, SVG, Lua and plugin documentation are not books. Apply exclusions to normal browsing, search, metadata tabs, collections and history.

Keep Amazon-only, protected or unsupported books out of KOReader while preserving their originals for the Amazon reader. Filename extension alone does not prove readability: inspect the container and test in the reader. Do not automate protected-content conversion.

Empty folders may have a legitimate purpose. Before hiding one, check for readable descendants with depth/item limits and a cache invalidated by folder changes. On I/O failure or an exceeded limit, do not confidently classify the folder as empty. Do not recursively delete directories to solve a display problem.

## Import a book

1. Use your own file, a compatible purchased edition or an edition legally offered by its author, publisher or library.
2. Confirm title, author and edition. Distinguish authorship, translation and editorial work.
3. Select one edition/language at a time; do not download duplicates automatically.
4. Validate EPUB ZIP integrity, OPF, real content and cover. For CBZ, validate pages and ComicInfo when available.
5. Preserve an existing cover; fill only a missing cover with a real image appropriate to the edition.
6. Record author, title, language, subjects and verified series/number.
7. Refresh the information/cover index using the supported mechanism for your release.
8. Check Authors, Series/Tags and Collections. Open the file and turn a page.

Metadata sidecars do not guarantee the UI's book-information database is current. Reindex only affected items; do not clear the whole cover cache as the first response. Preserve IDs, reading progress, bookmarks and annotations.

## Collections and future imports

Configure folder collections to scan when opened where supported. Native author, series and tag tabs derive from the metadata index and can include new titles. This is not a promise to create a custom named collection for every future author.

For programmatic collection imports, use the native API. Ordering fields must be numeric; preserve manual order and normalize only missing/invalid values. A collection without a usable order can break the native dialog.

An import routine is: validate → complete metadata/cover → update index → update collection membership → verify in the interface. Cache invalidation must track changes, not depend on a flag executed only once.

The example `examples/book_filter.py` is only a path/extension policy demonstration. It does not detect DRM, convert books or install an indexer.

## Download on the Kindle itself

Connect Wi-Fi and prefer the native catalog/authorized client. Choose one edition, verify the complete download, then check cover, author and content before refreshing the index. A controlled local workflow may also use an official download URL; do not log tokens or credentials.

The [Projecto Adamastor](https://projectoadamastor.org/catalogo/) was one source used for free Portuguese editions. [Project Gutenberg](https://www.gutenberg.org/) and [Standard Ebooks](https://standardebooks.org/) are other options. Check language, applicable rights and edition availability: a catalog is not a blanket license for every work by an author.

Do not copy another reader's personal selection merely to reproduce its visual style. New books should appear in the general library and appropriate categories; a separate new-arrivals collection is optional.

## Quality and integrity

Check ZIP CRC, OPF, substantive chapters, cover and author metadata. A file that opens can still be incomplete or contain accidental trial-converter notices. A negative text search does not prove a notice is absent from an image.

For a damaged personal file or accidental conversion text, prefer a clean original from an authorized source. Any local restoration must privately preserve the original and progress, retain the work's text, images and attribution and be checked by diff. Do not remove rights notices or protection to bypass access restrictions. A repair is not a new official edition or proof of editorial completeness.
