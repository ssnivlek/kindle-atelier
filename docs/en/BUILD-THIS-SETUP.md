# Build this setup: the complete route

**English** · [Português (Brasil)](../BUILD-THIS-SETUP.md) · [Home](../../README.md)

This is the main, ordered walkthrough—not just a checklist. The goal is a reader you enjoy opening: six large covers, discoverable authors and subjects, comfortable text, comics that fit, rotating artwork and useful in-reader tools. The optional e-ink home dashboard brings weather, forecast and controls to the same screen.

## What is included, and what is not

| You can reproduce from this guide | You configure independently |
|---|---|
| KOReader + SimpleUI presentation and reading defaults | Your compatible jailbreak and account authentication |
| Cover grid, library filters, metadata and collections | Your own legal book editions, covers and fonts |
| Separate comics behavior and wallpapers | Your private-network enrollment and access rules |
| Optional plugin/store/game installation | Your home-automation server, entities and credentials |
| Offline, reproducible home/library demonstration images | A production dashboard backend and authenticated actions |

This is a reproducible **setup recipe**, not a cloned firmware or a one-command installation of the private reference backend. The offline demo renders images only: its buttons do not control equipment. That boundary is deliberate, not a hidden missing download.

## 0. Prepare a private work area

You need a supported Kindle, cable, computer, Wi-Fi for network features and a private backup location. Use one reader at a time. Keep the public checkout separate from staging, backups and credentials.

```text
public-checkout/       documentation and original generic examples
private-staging/       official downloads and extracted packages
private-backup/        this reader's original files; never publish
```

On Linux, these inspection commands help distinguish device, filesystem and mount. Their output is for local use, not public issue attachments:

```sh
lsblk -o NAME,SIZE,FSTYPE,LABEL,TRAN
findmnt
```

Find the actual mounted Kindle yourself. Do not copy another person's device node or identifier.

## 1. Understand the jailbreak layer

**The reference devices were already jailbroken with WinterBreak**, confirmed by successful developer-key records. That is a historical fact about the reference—not a recommendation for every firmware. Jailbreak permits external code; it is not KOReader, SimpleUI or a replacement operating system.

Use the [official selection wizard](https://kindlemodding.org/jailbreaking/) for your model/firmware. The documented [WinterBreak route](https://kindlemodding.org/jailbreaking/WinterBreak/) does not support firmware 5.18.1 or later. If compatible, follow its current airplane-mode, reboot, host extraction, hidden-folder copy, safe eject and Store/Mesquito launch sequence. Complete the guide's post-jailbreak steps before installing reading software.

**If your Kindle is already jailbroken, do not run the exploit again to match a theme.** If the wizard selects another method, follow that method; do not downgrade by guessing or reuse another reader's files.

## 2. Keep jailbreak, hotfix and launcher separate

The reference used KUAL/MRInstaller and a verified Universal Hotfix installation. A hotfix supports the jailbreak environment; it is not the original jailbreak method. Copying an installer is not installation success.

- Follow [KindleModding's current post-jailbreak instructions](https://kindlemodding.org/) and the [Hotfix source/releases](https://github.com/KindleModding/Hotfix).
- Verify completion using the method's actual result/version, not merely a document icon.
- Preserve the supported update-protection mechanism. Do not turn Wi-Fi on during preparation without following the jailbreak guide's precautions.
- KUAL was the reference launcher. Newer upstream workflows may use a package manager or scriptlets instead; follow [KOReader's current Kindle installation guide](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices) for your situation.

No jailbreak binaries, installer logs or device backups are redistributed here.

## 3. Back up this reader before replacing apps

In a fresh terminal, edit both placeholder paths before running. This copies files to the computer; it is not an internal-system backup or a replacement for method-specific recovery instructions.

```sh
KINDLE='/path/to/mounted-kindle'
BACKUP_DIR='/path/to/private-backup'
test -d "$KINDLE/documents" || exit 1
test "$KINDLE" != "$BACKUP_DIR" || exit 1
mkdir -p "$BACKUP_DIR/reader-before"
rsync -a -- "$KINDLE/" "$BACKUP_DIR/reader-before/"
```

Check that the copy exists and contains the expected book sidecars/settings before changing anything. An upgrade must preserve this reader's progress, annotations, dictionaries and settings. Never use another person's authenticated backup as an install package.

## 4. Install the correct KOReader build

1. Check the [official package-selection section](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices) and [releases](https://github.com/koreader/koreader/releases).
2. The reference used `kindlehf`; the upstream package guidance targets firmware at/above 5.16.3 for that build. Confirm the currently installed firmware/ABI rather than choosing only by model name.
3. Download and extract on the computer first. For a fresh manual install, the package's `koreader/` and any supplied `extensions/` content go in the Kindle USB root as instructed upstream—not inside `documents/` or an extra archive wrapper.
4. For an upgrade, merge deliberately after backup. Do not overwrite private settings from a generic archive.
5. Finish the launcher setup for your firmware. Sync, safely eject and launch once. Confirm About reports the installed release and the reader recognizes touch correctly.

Expected layout for the KUAL-based reference:

```text
USB root/
  koreader/
    plugins/
    settings/
  extensions/         supported KUAL entries
  documents/          this reader's books and required scriptlets
  screensavers/       images, outside the book tree
```

Reference releases in this recipe are KOReader 2026.07.1, SimpleUI 3.1.0 and ZenPM 1.7.3. They are not promises of latest versions.

## 5. Add SimpleUI and build the bookshelf

Download [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) from its original project. Install its `.koplugin` folder directly in `koreader/plugins/`, restart normally and finish onboarding.

Open SimpleUI configuration from its menu. Establish these targets one group at a time:

| Area | Target | Check immediately |
|---|---|---|
| Start/home | Library/file manager, flat readable-book view | No storage-root technical folders |
| Cover mode | 3 columns × 2 rows in portrait | Exactly six cards |
| Captions | Title and author | Long titles do not consume the whole card |
| Progress | Reading/page indicators enabled | Open and read a sample first |
| Navigation | Authors, series, tags/subjects | Metadata tabs contain real book metadata |
| Top bar | Enabled; 24-hour clock | Fits this model's screen |

In SimpleUI 3.1.0, the reference cover-mode value is `simpleui_fc_cover_mode = "2_3"`; caption content is `simpleui_fc_captions_content = "title_author"`, with captions enabled. These are version-specific diagnostics, **not instructions to replace the whole settings file**. Prefer the UI. Do not interpret the internal string as three rows.

Open a book, return to the file view and restart once. If technical folders return, a one-time preference did not fix home behavior: the flat view must apply on each new FileManager instance. See [diagnosis](VALIDATION.md).

## 6. Import, index and classify books

Use one legal, readable edition per title. The [library guide](LIBRARY.md) explains ZIP/OPF/cover validation and targeted indexing. EPUB is the preferred reflowable format in this recipe. A native Amazon title is not automatically readable in KOReader.

For every import:

1. Validate file integrity and actual content.
2. Verify author, title, language and edition.
3. Keep its real cover; fill only a missing one.
4. Add verified subjects and series/number; never infer a series from a similar title alone.
5. Refresh affected information/cover records.
6. Include it in the general library and appropriate subject groups.
7. Open it, turn a page and confirm saved position on return.

Keep wallpaper, screenshots, installer packages and app assets out of every browsing/indexing surface. Preserve Amazon-only/protected originals for the native reader; hide unsupported content from KOReader rather than deleting it to improve a screenshot.

A collection is membership, not a second copy of a book. Remove optional new-arrivals collections without deleting their files. Native folder collections/metadata tabs should refresh new imports; custom named groups do not materialize automatically without their own import logic.

## 7. Set text defaults and a separate comics profile

Open a representative EPUB and configure:

| Setting | Reference target |
|---|---|
| Font | Readerly R when legally available, or a suitable licensed Unicode alternative |
| Size | 23 |
| Line spacing | 110% |
| Left/right margins | 30 / 30 in KOReader units |
| Top/bottom margins | 15 / 15 in KOReader units |
| Orientation | Portrait |
| Footer | Choose the desired page/progress/time fields; font must exist locally |

Use native controls to save defaults. Existing book-specific settings can override defaults; check one existing book and one fresh import. Keep annotations and position separate from formatting.

For CBZ/CBR and fixed-layout documents, start with **whole-page fitting, no reflow and no automatic crop**. Disable footer only for that profile if desired. Turn two pages without repeated zoom adjustments. Never apply the EPUB font/margin profile to comics.

## 8. Make sleep/wake and artwork feel finished

Prepare licensed or original grayscale images at 1072 × 1448 for these reference screens. Store them outside `documents/`, configure KOReader's image screensaver and rotation/order, and test two sleep cycles. Themes and image counts are personal choices; none are bundled here.

Enable the magnetic cover sensor and the intended screensaver-dismissal behavior. Close for several seconds, reopen and verify the interface actually resumes. A sensor setting alone is not a successful cover test. Do not disable suspend as a shortcut.

## 9. Add useful stores, plugins and games

Install [ZenPM](https://github.com/xZenLabs/zen-pm) using its official KOReader package. Add native OPDS catalogs through KOReader. Optional Bookdrop, Sudoku and 2048 sources are in [acknowledgments](../../ACKNOWLEDGMENTS.md).

Build a small everyday shortcut row: Library, Collections, ZenPM, Stores, optional dashboard, Settings and Power. Confirm the actual buttons open the installed handlers. A sandbox-wrapped callable table is still callable; do not disable the sandbox to fix a false unavailable message.

Authenticate accounts locally and store nothing in the public checkout. Plugin installation, catalog availability and permission to download a particular book are separate checks.

## 10. Configure native Wi-Fi and optional private access

First verify the native system connects to Wi-Fi. In KOReader, network selection should list unsaved networks and offer the native password keyboard. Airplane-mode changes need confirmation before cutting remote access.

For the reference's additional Tools menu, follow the [network implementation notes](NETWORK-AND-PANEL.md): use native NetworkMgr calls, force a fresh scan only for explicit selection and run long reconnect work asynchronously. Preserve native password handling.

Install the [Tailscale KUAL extension](https://github.com/mitanshu7/tailscale_kual) only after checking kernel/binary compatibility. Enroll each reader independently. A reconnect helper must reuse that device's state and require a bounded **real peer response** before declaring success. Finish normal SSH reauthentication if required; cached local state is not connection proof.

The public repo includes architecture and API guidance, not a preconfigured private-network plugin or destination. Never copy enrollment state, keys or another reader's settings to skip setup.

## 11. Build or inspect the optional dashboard

The home layout combines a large current-weather card, three forecast cards, interior/TV summaries and navigation to eight pages. Those pages cover home, climate, fan/light, timers, TV, directional remote, numeric keypad and system. The [network/panel guide](NETWORK-AND-PANEL.md) describes the production boundary and per-reader isolation.

To inspect the visual **without a device, accounts or server**, render the original fictional previews:

```sh
python3 -m venv /tmp/kindle-atelier-venv
. /tmp/kindle-atelier-venv/bin/activate
python3 -m pip install Pillow
python3 examples/render_demos.py --output-dir /tmp/kindle-atelier-demo
```

If a Unicode font is unavailable, add `--font /path/to/licensed-font.ttf`. The source uses no device data or network calls. Generated home/library images are visibly marked DEMO; they are not a working backend or live screenshots.

For production, use your own authorized automation server and obtain current conditions **and forecasts separately**. Keep credentials on the server, allowlist actions, authenticate requests, require confirmation for equipment changes and do not automatically repeat ambiguous actuator timeouts. Give each reader independent page/timer/telemetry state. Do not expose a private dashboard directly to the public Internet.

## 12. Repeat on the second model

Use [parity and maintenance](PARITY-AND-MAINTENANCE.md). Share the presentation/reading allowlist and compatible plugin versions—not books, sidecars, account state, network identity or wallpaper choices.

Check missing fonts, model-specific scaling and numeric Lua keys. JSON can silently turn zero-indexed footer order into string keys. Preserve typed structure and compare after reload. Wait for the old reader **and launcher wrapper** to finish before starting one new instance.

## 13. Final acceptance: actually use it

Do the [full validation checklist](VALIDATION.md) on **each** reader. Minimum acceptance: six covers, captions, progress, Authors/Collections, EPUB page turn, whole-page comic turn, stores loaded, cover close/open, normal exit/reopen and real network reconnect. Test forecast independently from current weather.

Remove temporary downloads, archive wrappers and caches left by this work. Inventory obsolete launchers before removing them; do not delete needed app folders just to hide them. Keep private rollback backups on the computer, not inside the public repository.

## Optional AI route

Give an agent this walkthrough plus [AI-WORKFLOW.md](AI-WORKFLOW.md). Ask it to execute one phase at a time, record private evidence and stop before crossing an unsupported compatibility gate. Keep a single restart owner if using parallel agents. The standard of proof stays the same with or without AI.
