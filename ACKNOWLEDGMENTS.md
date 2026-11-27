# Acknowledgments and original sources

**English** · [Português (Brasil)](ACKNOWLEDGMENTS.pt-BR.md) · [Home](README.md)

Kindle Atelier assembles documentation around existing community work. The reading engine, interfaces, catalogs and tooling belong to their original authors. Thank you to the maintainers, translators, accessibility contributors, testers, documentation writers and ebook volunteers who make these projects possible.

## Direct references and related optional components

This list records public technical sources and examples, **not a personal inventory or proof that every optional service is configured**. Follow each project's source, credits, license and current installation instructions.

| Original source | Authors / community | Role |
|---|---|---|
| [KOReader](https://github.com/koreader/koreader) | KOReader contributors | Reading engine, native UI/network APIs, OPDS and user documentation |
| [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) | doctorhetfield-cmd and contributors | Library presentation, metadata navigation and shortcuts |
| [ZenPM](https://github.com/xZenLabs/zen-pm) | ZenLabs and contributors | Plugin/package catalog and management |
| [Kindle Modding Wiki](https://kindlemodding.org/) | KindleModding community | Model/firmware guidance, jailbreak and KUAL/MRPI prerequisites |
| [KUAL / MRPI guide sources](https://github.com/KindleModding/kindlemodding.github.io) | KUAL, MRPI and MobileRead maintainers/contributors | Original community launcher and package-installer work; follow authors and source links in the guide |
| [Tailscale KUAL extension](https://github.com/mitanshu7/tailscale_kual) | mitanshu7 and contributors | Kindle private-network integration reference |
| [Tailscale documentation](https://tailscale.com/kb/) | Tailscale and contributors | Networking, independent identities and authentication concepts |
| [TRMNL KOReader plugin](https://github.com/usetrmnl/trmnl-koreader) | TRMNL and plugin contributors | Upstream KOReader display client used as the basis for a local extension |
| [TRMNL Framework](https://trmnl.com/framework) | TRMNL and contributors | E-paper layout and typography inspiration; not an official integration claim |
| [Home Assistant](https://www.home-assistant.io/) | Home Assistant contributors | Optional authorized automation/data-source architecture |
| [Bookdrop](https://github.com/codep-alt/bookdrop) | codep-alt and contributors | Optional in-reader catalog client discussed in the guides |
| [Z-Library KOReader plugin](https://github.com/ZlibraryKO/zlibrary.koplugin) | ZlibraryKO and contributors | Optional third-party client source reference; no accounts, credentials or content included |
| [KOReader contrib](https://github.com/koreader/contrib) | KOReader plugin community | Discovery of optional plugins and their original sources |
| [2048 plugin](https://github.com/stefan-misik/game2048.koplugin) | stefan-misik and contributors | Optional game; follow its upstream credits for the game lineage |
| [Sudoku plugin](https://github.com/omer-faruq/sudoku.koplugin) | omer-faruq and contributors | Optional game; upstream documents its puzzle-data attribution |
| [Sudoku puzzle bank](https://github.com/grantm/sudoku-exchange-puzzle-bank) | grantm and SudokuExchange contributors | Puzzle-bank source referenced by the Sudoku plugin |
| [Inter](https://github.com/rsms/inter) | Rasmus Andersson and contributors | Dashboard typeface; font is not redistributed here |
| [OPDS](https://opds.io/) | OPDS community | Open catalog/discovery specifications |
| [Projecto Adamastor](https://projectoadamastor.org/catalogo/) | Projecto Adamastor contributors and credited authors/editors | Portuguese ebook-source example; no books or covers redistributed |
| [Project Gutenberg](https://www.gutenberg.org/) | Project Gutenberg volunteers and credited rights holders | Public catalog/source example |
| [Standard Ebooks](https://standardebooks.org/) | Standard Ebooks contributors and credited rights holders | Public catalog/source example |
| [ManyBooks](https://manybooks.net/) | ManyBooks and credited rights holders | Catalog option visible in the reviewed OPDS capture |
| [Internet Archive](https://archive.org/) | Internet Archive and contributing institutions | Catalog option visible in the reviewed OPDS capture |
| [textos.info](https://www.textos.info/) | textos.info and credited authors | Catalog option visible in the reviewed OPDS capture |
| [Gallica](https://gallica.bnf.fr/) | Bibliothèque nationale de France and partner institutions | Catalog option visible in the reviewed OPDS capture |
| [Pillow](https://github.com/python-pillow/Pillow) | Pillow contributors | Image-rendering library used by the local dashboard architecture |
| [LuaJIT](https://github.com/LuaJIT/LuaJIT) | Mike Pall and LuaJIT contributors | Runtime used by KOReader; inspect upstream attribution for bundled dependencies |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Gitleaks contributors | Additional publication secret-scanning tool |

## Attribution and licenses

- The original generic documentation and examples in this repository are available under the [MIT License](LICENSE). The original copyright notice remains intact after the project rename.
- Upstream code, packages, fonts, icons, trademarks, book text and covers retain their respective licenses and attribution requirements. MIT here does **not** relicense them.
- Inter's upstream project documents the SIL Open Font License. No font binary is included here.
- The screenshots show real generic interface pages. Logos and product names remain the property of their respective owners; images are not an endorsement or partnership claim.
- The local dashboard extension is not shipped. Credit to the upstream TRMNL KOReader plugin does not imply that this guide is an official TRMNL product.
- Catalog availability is not blanket permission to redistribute a work. Respect each edition's source, credits and applicable rights.
- This repository does not redistribute device backups or bundled upstream applications. If you distribute a derivative elsewhere, preserve the required notices and comply with that upstream license, including source obligations where applicable.

## Keep the chain of credit

When contributing, identify the original source of any borrowed code or design, retain its notices and state what you changed. Link the original project rather than substituting an unverified mirror. If a direct dependency or attribution is missing, submit a focused correction with its canonical source and license. Never attach private configuration to demonstrate provenance.

## Jailbreak and persistence sources

Special thanks to [Hackerdude and WinterBreak contributors](https://github.com/KindleModding/WinterBreak), including the maintainers/testers credited by the [original guide](https://kindlemodding.org/jailbreaking/WinterBreak/), and [KindleModding Hotfix](https://github.com/KindleModding/Hotfix), based on NiLuJe's work. These are upstream foundations, not code authored by Kindle Atelier.

The offline demonstration renderer uses a locally installed Unicode font, such as [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) or [DejaVu](https://dejavu-fonts.github.io/). Font binaries are not distributed.
