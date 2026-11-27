# Kindle Atelier

**English** · [Português (Brasil)](README.pt-BR.md)

### Two Kindle models. One consistent reading experience. Separate personal data.

A documented setup for **Kindle Paperwhite 4 (10th generation)** and **Kindle Basic 2022 (11th generation / KT5)**, using KOReader and SimpleUI. Follow the **manual route without AI**, or use the **AI-assisted workflow** with the same checks.

> Documentation, declarative profiles and small examples—not a firmware image or universal installer. Jailbreak and KUAL are separate, model/firmware-dependent prerequisites. No device backups, authenticated settings or private backend are distributed.

## At a glance

| Reading | Organization | Tools |
|---|---|---|
| Six covers: **3 columns × 2 rows** | Flat, readable-books-only library | ZenPM and native OPDS catalogs |
| Title, author and reading progress | Authors, verified series and subjects | Optional games and compatible plugins |
| Shared text-reading defaults | Real covers and targeted indexing | Native Wi-Fi selection and airplane mode |
| Separate whole-page comics profile | Technical folders and native-only books excluded | Optional private-network reconnect and dashboard |

Keep each reader's books, annotations, reading position, accounts, network identity and wallpapers independent. Match the experience, **not the owner's data**.

## Real interface screenshots

Selected public catalog and navigation pages only: no personal library, accounts, location or network identifiers. The dashboard capture excludes its telemetry footer.

<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/panel-remote.png" width="260" alt="Real e-ink dashboard remote-navigation page, without private telemetry" /></a>
<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/opds-catalogs.png" width="260" alt="Native OPDS public catalog screen" /></a>
<a href="docs/en/SCREENSHOTS.md"><img src="assets/screenshots/zenpm-catalog.png" width="260" alt="Real ZenPM catalog and operations menu" /></a>

[Full-size screenshots and privacy review](docs/en/SCREENSHOTS.md). These are real interface captures, not AI mockups. The local dashboard is inspired by e-ink dashboards; it is not an official TRMNL client.

## Choose your guide

| Topic | English | Português (Brasil) |
|---|---|---|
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

The publication checker uses an explicit file allowlist and locks the three reviewed PNGs by hash. Review actual content and Git history too; automated checks are not a guarantee.

Original documentation and examples: [MIT License](LICENSE). Upstream projects and their assets retain their own licenses. This project is not affiliated with Amazon or the upstream projects.
