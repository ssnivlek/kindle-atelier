# Validation and troubleshooting

**English** · [Português (Brasil)](../VALIDATION.md) · [Home](../../README.md)


## Per-reader checklist

- [ ] Model, firmware and compatible package identified.
- [ ] Only one main KOReader instance and launcher active.
- [ ] Library opens with six covers, title/author and progress indicators.
- [ ] Fresh startup and returning from a book do not expose technical root folders.
- [ ] Authors, series and subjects agree with metadata.
- [ ] Collections open and counts match readable books.
- [ ] Wallpapers, application assets and protected books stay out of the bookshelf.
- [ ] EPUB opens, turns pages and retains position/annotations.
- [ ] Comics use whole-page fitting without repeated zoom adjustments.
- [ ] OPDS opens; ZenPM loads a real catalog; optional games start.
- [ ] Intended wallpapers appear during sleep.
- [ ] Magnetic cover closes/wakes the reader, without an extra gesture if configured.
- [ ] Private network reconnects without sharing another reader's identity.
- [ ] Network chooser shows unsaved networks and opens/cancels the native password keyboard.
- [ ] Airplane mode requires confirmation before Wi-Fi is cut.
- [ ] Reconnect requires a live peer response, not just cached local state.
- [ ] Shared defaults preserve Lua types and reference installed fonts.
- [ ] Optional dashboard distinguishes current weather, forecast and stale data.

## Known failure modes

| Symptom | Check | Fix |
|---|---|---|
| Technical folders shown as book covers | Browser fell back to physical storage root | Enter flat-library mode on each new file manager, not just once |
| Missing covers/authors despite sidecars | Stale book-information index | Refresh only verified affected records/covers through native mechanisms |
| Collections will not open | Missing numeric order | Native API and numeric order without overwriting manual choices |
| Button says unavailable but plugin exists | Sandbox wraps its handler | Accept functions and callable objects while preserving the sandbox |
| White display after reload | Overlapping launchers or late cleanup | Fully drain old reader and wrapper before starting one instance |
| USB errors after reconnecting | Mount references the old device | Reidentify/remount the correct volume before writing |
| Weather works, forecast does not | Forecast API or error cache | Validate separate response, invalidate failure and refresh the image |
| Cover appears not to wake the reader | Sensor, native event or redraw | Verify each stage before changing power settings |
| Only current Wi-Fi network appears | Connected-profile fast path | Force scan only for explicit network selection |
| Reconnect says connected while unreachable | Cached state mistaken for connectivity | Require a bounded live peer probe |
| Footer differs despite equal JSON | String keys replacing numeric indices | Preserve Lua types and verify the native structure |

KOReader may sandbox plugin handlers as tables with `__call`. Checking only `type(handler) == "function"` can falsely report unavailable. The [Lua example](../../examples/callable_handler.lua) demonstrates callable detection without removing sandbox protection; adapt it only if your installed release still has this issue.

For a magnetic cover, enabling the sensor does not prove it activates at the right point. Privately observe close/open events, check power state and then the display. Do not disable suspend as a workaround when events and UI recovery already work. Test without nearby magnets. Never inject another model's copied input/power events.

Hashes, unit tests, backend images and mocks are not proof of physical interaction. Record private test evidence and distinguish pending checks.

## Comparing two models

Use [parity and maintenance](PARITY-AND-MAINTENANCE.md) to separate shared preferences from personal data. The [public captures](SCREENSHOTS.md) show generic interface pages only, not proof of every checklist item.
