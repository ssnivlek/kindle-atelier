# Match readers without cloning people

**English** · [Português (Brasil)](../PARITY-AND-MAINTENANCE.md) · [Home](../../README.md)


Share presentation and reading defaults, **not accounts, history or network identity**. Different models still need their own packages and hardware paths.

## Synchronization policy

| Share through an explicit allowlist | Keep per reader |
|---|---|
| 3 × 2 grid, captions and indicators | Books, edition-specific covers and annotations |
| Available font, size, margins and spacing | Reading positions and reading time |
| Footer options and generic gestures | Accounts, cookies and credentials |
| Shortcuts and compatible plugins | Private-network state and identifiers |
| Indexing policy and comics profile | Wallpapers and individual choices |

## Without AI: repeat settings in the UI

1. Record only reading/presentation settings on the reference reader. Do not export its whole configuration.
2. On the target, verify model, firmware, ABI and plugin versions.
3. Install matching fonts only if their licenses permit. A missing font file can trigger a different-looking fallback despite matching preferences.
4. Match six covers, title, author and progress. Assess scaling on the actual screen, not just pixel dimensions.
5. In a test EPUB, verify font, margins, line spacing, pagination and footer. Save defaults with native controls.
6. In a comic, verify a separate whole-page profile. Do not apply reflowable-text settings to fixed pages.
7. Compare menus, collections, stores, networking and games through their actual buttons.
8. Check normal exit/reopen, cover close/open and library return. Preserve each reader's private data.

## With an AI agent or script: controlled comparison

Use an allowlist of reading/presentation keys, not a full dump. Compare native Lua types and structure, font availability and plugin versions/enabled state. This reference checked 50 reading preferences, 10 style options, eight common plugin records and three network-source files. That is evidence for the selected settings—not byte-for-byte device equivalence or a physical test of every function.

**JSON pitfall:** a Lua table with numeric indices including zero can become a JSON object with string keys. A JSON diff can look equal while footer ordering breaks. Preserve trusted native Lua serialization, or narrowly normalize the expected indices, then compare their types again. Loading Lua executes code: never load untrusted settings.

Migrations should be small, idempotent and preserve later individual changes. Privately back up only affected files before editing. Verify hashes, structure and behavior afterward.

## One general library, multiple ways to browse

The main view should include all readable books on that reader. Authors, verified series and subjects are other views of the same library. A temporary new-arrivals collection is optional; removing it must not delete books or their subject associations.

Use the native API to remove a collection and first confirm all its books are in the general library. Removing membership, deleting a file and hiding an incompatible format are different actions.

## Reload without a white screen

1. Save the reader's current work.
2. Prefer normal exit.
3. If maintenance requires a controlled restart, wait for **both the reader process and its launcher wrapper** to finish.
4. Confirm no old instance remains before launching exactly one replacement.
5. Check the book/library returns and the saved position survives.

The wrapper may need time to restore services after the reader exits. Starting another instance during cleanup can leave a blank display. Reader worker processes alone do not imply multiple main instances.

## Old files and ongoing maintenance

- Hide technical files from presentation without deleting dependencies.
- Remove only components inventoried as obsolete, preserving necessary rollback material privately on the computer.
- Refresh only affected cover/index records; do not wipe a database to fix one missing cover.
- Reapply local patches only if still needed in a new release; inspect upstream source and the diff first.
- Reidentify volume/device after USB reconnection; do not keep writing to a stale mount.
- Keep real screenshots, reports and backups outside the public checkout.
