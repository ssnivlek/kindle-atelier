# Manual setup, without AI

**English** · [Português (Brasil)](../MANUAL.md) · [Home](../../README.md)


Use your computer's file manager and the Kindle interface. Menu names can vary by release; follow the installed plugin's documentation when they differ.

## 1. Prepare over USB

1. Connect one reader at a time and confirm its volume. Never operate on a stale mount left by a disconnected device.
2. Copy a backup to a **private** computer folder outside this repository.
3. Download a compatible official KOReader release. Extract it to the location specified in its installation guide, normally `koreader/` in user storage.
4. For upgrades, preserve this reader's settings, reading databases, dictionaries, fonts and book sidecars. Replace application files deliberately; do not pile up old launchers.
5. Install the KUAL extension specified by KOReader's documentation. Preserve jailbreak components and MRInstaller.
6. Download SimpleUI from its official source and place the extracted `.koplugin` folder in `koreader/plugins/`. Do not leave an extra ZIP wrapper directory in between.
7. For ZenPM, use the [KOReader plugin package for the correct platform](https://github.com/xZenLabs/zen-pm/blob/main/docs/installation.md). A store does not require installing another complete launcher.
8. Safely eject. Start KOReader and finish SimpleUI onboarding before customizing presentation.

On Linux, verify the correct device before using privileged mounting. **Device size** and **filesystem size** can differ; do not substitute one for the other. Identify the volume again after reconnecting. Use UTF-8-compatible FAT mounting for accented filenames.

## 2. Interface and library

- Start in the file manager/library.
- Enable SimpleUI's library browser and flat book view.
- Set portrait cover grid to **3 columns and 2 rows**, with title/author captions and progress indicators.
- Use the book folder as library root or the flat-view feature. Do not present the entire storage root as a bookshelf.
- Enable authors, series and tag tabs. Group series only when metadata is coherent.
- Check both a fresh launch and returning from a book. A saved preference or one-time migration may not prevent a later fallback to the physical root.
- Add shortcuts for library, collections, ZenPM, catalogs, settings and power. A private dashboard is optional and needs its own configuration.

Keep only one primary replacement interface enabled. Inventory obsolete components before removing them; unfamiliar assets, working folders and binaries may be dependencies.

## 3. Text reading

Open an EPUB and choose a legally installed font. The reference profile uses `Readerly R` when available, size **23**, line spacing **110%**, side margins **30** and top/bottom margins **15**, in KOReader's units. A suitable free font is an alternative.

Save defaults using the controls supported by your release. Configure progress bar, pagination, gestures and orientation through the UI. Existing per-book overrides can remain; review them separately. When matching readers, copy only an explicit allowlist of reading options, never the full settings file or history folder.

## 4. Comics and fixed-layout documents

Use readable, unprotected CBZ/CBR/PDF files with valid pages and credits. Start with whole-page fitting, no reflow and no automatic cropping. Manual zoom remains available. If you need more page space, hide the footer **in that profile**, not across all novels.

Save defaults by type/profile as supported by the installed version. Do not apply EPUB font and margin preferences to comics. Turn a page without having to adjust zoom again.

## 5. Wallpapers and magnetic cover

Prepare **1072 × 1448** grayscale images with strong tonal separation. Keep them in a dedicated screensaver folder outside the book tree. Choose random/rotating images and, if desired, KOReader's alphabetical cycle. Do not add a background service for a feature the reader already provides.

Keep the magnetic sensor enabled and choose screensaver dismissal without an additional gesture if desired. Close the cover for a few seconds, then reopen it. The sensor path depends on the model; do not write to a path copied from another reader.

## 6. Plugins, stores and games

Install compatible versions through ZenPM or their official sources. OPDS is part of KOReader; add public/authorized catalogs through its menus. Bookdrop, Sudoku and 2048 are optional examples, not reading prerequisites.

Verify each **button** opens its target, the store loads a real catalog and each optional game starts. Files on disk are not runtime proof. Authenticate locally in the client; do not put credentials into public JSON, shell, issues or documentation.

## 7. Finish USB preparation

Complete writes, synchronize and safely eject. USB storage mode prevents some runtime tests. After ejecting, validate reading, suspend, cover and private networking with the [checklist](VALIDATION.md).

## 8. Launcher and maintenance menu

Keep only useful, compatible KUAL entries: launch KOReader, connect private network if configured, optional local backup and maintenance/MRInstaller. These labels are interface choices, not functions installed by this repository. Do not remove jailbreak or recovery components to simplify a menu.

Everyday work should happen inside KOReader/SimpleUI. The [network guide](NETWORK-AND-PANEL.md) explains native Wi-Fi, airplane-mode and reconnect flows; the [parity guide](PARITY-AND-MAINTENANCE.md) explains replication between models.

## 9. Upgrade without losing the result

Record versions and settings, preserve private data outside the public checkout and install compatible releases. Review local patches against new upstream sources; remove patches whose fixes are already upstream. Recheck flat library, six covers, reading, collections, stores, cover, normal exit/reopening and networking. Never clone one reader's authenticated backup onto another.
