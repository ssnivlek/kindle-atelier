# Real screenshots, without private data

**English** · [Português (Brasil)](../SCREENSHOTS.md) · [Home](../../README.md)


| Image | Type | Data |
|---|---|---|
| Home dashboard | Generated with public source | Entirely fictional |
| Six-book grid | Generated with public source | Entirely fictional |
| Remote page | Real capture without footer | Generic navigation only |
| OPDS | Full real capture | Public catalogs |
| ZenPM | Full real capture | Public package catalog |

These captures came from the Kindle Basic 2022 interface during setup. They are not mockups or AI-generated images. They show generic catalog pages and dashboard navigation, not a personal library, network identities, accounts, endpoints or authenticated configuration. Selection is deliberately limited for privacy.

Catalog captures are full-frame. The panel capture records the first 1340 vertical pixels, excluding the telemetry footer. Pixels inside the captured areas were not retouched. The PNGs contain no textual PNG/EXIF metadata. Time and item counts may change. A screenshot proves the page shown at that moment, not future availability of every listed service.

## OPDS catalogs

**Language notice: Brazilian Portuguese (PT-BR).** The reference device interface, all three real captures and both fictional layout demonstrations use PT-BR. The guides are bilingual; the images intentionally retain Portuguese interface labels.

![Native OPDS public catalog page](../../assets/screenshots/opds-catalogs.png)

KOReader's native OPDS start page, opened through the UI shortcut. Listed sources are catalog options; verify each work's licensing and availability at its source.

## ZenPM

![Real ZenPM catalog and operations menu](../../assets/screenshots/zenpm-catalog.png)

A loaded catalog with reload, sources and settings actions. Version numbers inside package cards refer to those packages, not the manager itself.

No Wi-Fi lists, authentication screens, private dashboard states, library or history are published. Future library demonstrations should use a separate demo installation with public-domain books and no personal accounts.

## TRMNL-inspired e-ink dashboard

![Real e-ink dashboard remote-navigation page](../../assets/screenshots/panel-remote.png)

A real navigation-page capture on Kindle Basic 2022. The battery/signal footer is outside the captured region. Only generic commands are visible: no location, equipment states, network name, service address, device identifier or credential. The manufacturer label is generic implementation text, without a model or individual identifier. No equipment command was executed for this capture; only page navigation.

This is a local implementation inspired by e-ink dashboards, not an official TRMNL product/client. The capture demonstrates appearance; the private backend, authenticated settings and live data are not distributed. See [architecture and networking](NETWORK-AND-PANEL.md).

## Home and library: reproducible public demonstrations

![Home dashboard with fictional weather and forecasts](../../assets/demos/dashboard-home-demo.png)

![Six-cover grid with fictional books](../../assets/demos/library-grid-demo.png)

These two images **are not device screenshots**. They are layout illustrations produced by the [original renderer](../../examples/render_demos.py), without device, server or account data. Location, temperature, forecast, equipment state, books, authors and progress are invented examples. The geometric covers are drawn by code and do not depict commercial editions. Typography follows a locally available Unicode font, not proof of the reader's font.

The home image demonstrates the weather/forecast/summary/navigation composition. The library image demonstrates 3 × 2, captions and progress; it does not exactly reproduce every SimpleUI detail. The DEMO footer remains visible. Regenerate them using phase 11 of the [complete walkthrough](BUILD-THIS-SETUP.md). The renderer makes no connections and does not implement working controls.
