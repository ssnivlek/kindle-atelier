# Contributing to Kindle Atelier

**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Home](README.md)

Small documentation fixes, verified compatibility notes and original generic examples are welcome. This is an independent community guide, not a universal device installer.

## Before opening a pull request

1. Keep the English and Brazilian Portuguese guides aligned and their language links working.
2. Use an isolated checkout. Never add actual device settings, backups, logs, databases, credentials, private network identifiers, books or reading history.
3. Identify model/firmware compatibility without attaching serials or personal screenshots. Distinguish live-device results from simulations.
4. Credit original projects and follow their licenses. Do not add third-party code or binary assets without checking redistribution requirements.
5. Keep changes scoped. Do not replace the explicit publication allowlist with a broad wildcard.
6. Run the checks below and inspect the actual diff and Git identity before committing.

```sh
python3 tools/check_publication.py
python3 tools/validate_profiles.py
git diff --check
```

Use a secret scanner on both working files and Git history before public submission. Only the five reviewed, hash-locked PNGs are allowed: three real captures and two labeled fictional demonstrations. A new screenshot needs a separate visual privacy/rights review and an explicit allowlist change; do not publish a personal screenshot and ask reviewers to redact it afterward.

Issues must contain generic reproduction steps, versions and the relevant public source link—not private endpoints, authentication links or tokens. If credentials were accidentally committed, stop publication, revoke them through the relevant service and clean the affected history before resuming; do not paste their values into an issue.

Original contributions are made under the [MIT License](LICENSE); this does not override upstream rights. Preserve the [acknowledgments](ACKNOWLEDGMENTS.md).

Two additional layout demonstrations use only fictional data, are marked DEMO and are hash-locked. They must not be described as real screenshots. The public renderer does not read device files, credentials or telemetry.
