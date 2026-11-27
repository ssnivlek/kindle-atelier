# Compatibility

**English** · [Português (Brasil)](../COMPATIBILITY.md) · [Home](../../README.md)


| Item | Paperwhite 4 | Basic 2022 / KT5 |
|---|---|---|
| Generation | 10th | 11th |
| Connector | Micro-USB | USB-C |
| Visible area used in this setup | 1072 × 1448 | 1072 × 1448 |
| Interface | KOReader + SimpleUI | KOReader + SimpleUI |
| Profile | `profiles/paperwhite4.json` | `profiles/basic2022.json` |

Matching pixel dimensions do not imply matching hardware. Touch controllers, magnetic-cover sensor paths, kernel, framebuffer stride and suspend behavior can differ. Do not copy input-event commands between models.

## Before making changes

1. Identify model and firmware using the Kindle interface and the jailbreak project's compatibility guide.
2. Confirm that jailbreak and KUAL already work. This repository does not bypass unsupported models or firmware.
3. Read the [KOReader Kindle installation instructions](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices). Choose the package for **your firmware and ABI**, not just the model name.
4. Make a private local backup of books, sidecars, settings, annotations and extensions before replacing an installation.
5. Check storage and battery. USB-C alone does not guarantee a particular transfer speed.

The reference setup used the KOReader `kindlehf` package with compatible firmware. That does not make it suitable for every Kindle. There is no need to update firmware merely to match the appearance of two readers.

## What may be shared

Share **presentation preferences**, compatible plugin choices, organization policies and appropriately licensed fonts. Keep each device's books, annotations, progress, service credentials, Tailscale identity and private dashboard configuration separate.

## Jailbreak in the reference setup

Both models were already jailbroken using **WinterBreak**, confirmed in private developer-key records. Those logs are not published. WinterBreak, Hotfix, KUAL and KOReader are separate layers. Use the [complete walkthrough](BUILD-THIS-SETUP.md) to understand the sequence and repeat only the path compatible with your own firmware.
