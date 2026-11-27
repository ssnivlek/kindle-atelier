# Kindle Atelier

**English** · [Português (Brasil)](README.pt-BR.md)

### A pocket reading studio. A tiny e-paper dashboard. Two Kindle generations.

There is something delightful about giving an e-ink screen a whole new set of everyday jobs. Open a bookshelf with six generous covers, browse by author, settle into a carefully tuned novel, turn a full-page comic, then bring up weather and a three-day forecast—all on the same quiet display.

**Kindle Atelier is the recipe behind that experience.** We brought a Paperwhite 4 and a Basic 2022 to a consistent KOReader + SimpleUI workflow, with independent libraries, rotating artwork, in-reader tools and an optional eight-page dashboard. The interesting part is how the pieces fit together: metadata becomes navigation, covers become a proper shelf, and a reconnect button checks a real connection instead of trusting stale state.

**Want to build it? Start with the [complete, ordered walkthrough](docs/en/BUILD-THIS-SETUP.md).** It explains the WinterBreak foundation, hotfix/launcher layers, USB preparation, exact presentation targets, reading profiles and validation. Choose the manual route or use the same phases with an AI agent.

> Documentation, declarative profiles and small examples—not a firmware image or universal installer. Jailbreak and KUAL are separate, model/firmware-dependent prerequisites. No device backups, authenticated settings or private backend are distributed.

## At a glance

| Reading | Organization | Tools |
|---|---|---|
| Six covers: **3 columns × 2 rows** | Flat, readable-books-only library | ZenPM and native OPDS catalogs |
| Title, author and reading progress | Authors, verified series and subjects | Optional games and compatible plugins |
| Shared text-reading defaults | Real covers and targeted indexing | Native Wi-Fi selection and airplane mode |
| Separate whole-page comics profile | Technical folders and native-only books excluded | Optional private-network reconnect and dashboard |

Keep each reader's books, annotations, reading position, accounts, network identity and wallpapers independent. Match the experience, **not the owner's data**.

## The experience: home dashboard and bookshelf

<a href="docs/en/SCREENSHOTS.md"><img src="assets/demos/dashboard-home-demo.png" width="390" alt="Fictional demo of the home dashboard: current weather, three forecast cards and navigation" /></a>
<a href="docs/en/SCREENSHOTS.md"><img src="assets/demos/library-grid-demo.png" width="390" alt="Fictional demo of a six-cover bookshelf with title, author and progress" /></a>

**These two images are reproducible layout demonstrations, not screenshots or live readings.** Every location, measurement, title, author and progress value is fictional; the footer says DEMO. They show the home-screen composition and bookshelf concept without exporting anyone's library or telemetry. The [original renderer](examples/render_demos.py) is included; the font may differ from the device's installed font.

The working reference dashboard has eight pages: **overview, climate, fan/light, timers, TV, remote, keypad and system**. Current weather and forecast are separate data paths. The private backend itself is not distributed; the [guide](docs/en/NETWORK-AND-PANEL.md) explains its boundary and architecture.

### Real device captures

**Interface language: Brazilian Portuguese (PT-BR).** The reference setup, real screenshots and layout demonstrations shown here use PT-BR. The documentation is available in English and PT-BR; reading the English guide does not switch the device interface to English.

<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/panel-remote.png" width="245" alt="Real remote-navigation page captured on a Kindle" /></a>
<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/opds-catalogs.png" width="245" alt="Real native OPDS public catalog screen" /></a>
<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/zenpm-catalog.png" width="245" alt="Real ZenPM catalog and operations menu" /></a>

[Full-size images, provenance and privacy review](docs/en/SCREENSHOTS.md). The three captures above are real; the two hero images are demos. No account, location, personal book list or network identifier is published. This is an independent local dashboard adaptation, not an official TRMNL product.

## The finishing touches

- **A shelf that feels like a shelf:** six readable covers, captions, author/series/subject navigation and visible progress—not a storage-root directory dump.
- **Two kinds of reading, two profiles:** carefully spaced EPUB text and whole-page comics, with each book's position and annotations preserved.
- **A home screen worth keeping open:** current weather, forecast cards, indoor summaries and touch navigation to eight dashboard pages.
- **Useful tools within reach:** stores, optional games, Wi-Fi/password selection, confirmed airplane-mode changes and real-connectivity reconnect checks.
- **Artwork and wake behavior:** grayscale wallpaper rotation, magnetic-cover resume and normal exit/reopen checked on the reference readers.
- **A repeatable process:** model-aware preparation, small reversible changes, native APIs and real-device validation. [Walk through every phase](docs/en/BUILD-THIS-SETUP.md).

## Choose your guide

| Topic | English | Português (Brasil) |
|---|---|---|
| **Complete ordered build, from prerequisites to final checks** | [**Build this setup**](docs/en/BUILD-THIS-SETUP.md) | [**Como repetir o setup**](docs/BUILD-THIS-SETUP.md) |
| Supported models and prerequisites | [Compatibility](docs/en/COMPATIBILITY.md) | [Compatibilidade](docs/COMPATIBILITY.md) |
| USB preparation and complete manual setup | [Manual setup](docs/en/MANUAL.md) | [Configuração manual](docs/MANUAL.md) |
| Books, covers, metadata and automation | [Library](docs/en/LIBRARY.md) | [Biblioteca](docs/LIBRARY.md) |
| Doing the same work with an AI agent | [AI workflow](docs/en/AI-WORKFLOW.md) | [Fluxo com IA](docs/AI-WORKFLOW.md) |
| Wi-Fi, airplane mode, private network and dashboard | [Network and panel](docs/en/NETWORK-AND-PANEL.md) | [Rede e painel](docs/NETWORK-AND-PANEL.md) |
| Matching two readers and maintaining them | [Parity and maintenance](docs/en/PARITY-AND-MAINTENANCE.md) | [Paridade e manutenção](docs/PARITY-AND-MAINTENANCE.md) |
| Runtime checks and troubleshooting | [Validation](docs/en/VALIDATION.md) | [Validação](docs/VALIDATION.md) |
| Reviewed interface captures | [Screenshots](docs/en/SCREENSHOTS.md) | [Capturas de tela](docs/SCREENSHOTS.md) |
| What must never be published | [Privacy](docs/en/PRIVACY.md) | [Privacidade](docs/PRIVACY.md) |

The [JSON profiles](profiles/) describe configuration targets; **KOReader does not import them directly**. Configure options through the UI and verify their names in your installed release. The [examples](examples/) are standalone utilities, not ready-to-overlay plugin patches.

## Open source and acknowledgments

Original documentation and examples are **MIT-licensed**. [Contributions are welcome](CONTRIBUTING.md). Full [acknowledgments and original sources](ACKNOWLEDGMENTS.md) preserve upstream authorship and licensing.

## Upstream projects

Use compatible official releases rather than redistributing device backups:

- [KOReader](https://github.com/koreader/koreader) and its [user guide](https://koreader.rocks/user_guide/).
- [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin).
- [ZenPM](https://github.com/xZenLabs/zen-pm).
- [Kindle Modding Wiki](https://kindlemodding.org/) for jailbreak and KUAL compatibility.
- [Tailscale KUAL extension](https://github.com/mitanshu7/tailscale_kual) and [official Tailscale documentation](https://tailscale.com/kb/).

## Scope and limits

Reference versions: **KOReader 2026.07.1 · SimpleUI 3.1.0 · ZenPM 1.7.3**. These identify the documented setup, not the latest available releases. Check current releases and compatibility before installation.

The reference setup was exercised on both models. The generic files here pass local format/example checks; they do not replace testing on your reader. No books, commercial covers, fonts, themed wallpapers, private-network state or personal-library screenshots are included. The optional dashboard's authenticated backend is intentionally not shipped.

## Local checks

Python 3 only; no dependencies are installed and these commands do not access the network:

```sh
python3 tools/check_publication.py
python3 tools/validate_profiles.py
```

The publication checker uses an explicit file allowlist and locks the five reviewed PNGs by hash (three captures and two labeled demos). Review actual content and Git history too; automated checks are not a guarantee.

Original documentation and examples: [MIT License](LICENSE). Upstream projects and their assets retain their own licenses. This project is not affiliated with Amazon or the upstream projects.
