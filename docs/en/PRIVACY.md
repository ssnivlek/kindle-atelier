# Privacy and publication

**English** · [Português (Brasil)](../PRIVACY.md) · [Home](../../README.md)


This repository contains freshly written generic documentation, not an export of devices or their operating environment.

## Never include

- Passwords, tokens, cookies, SSH keys or catalog credentials.
- Tailscale identities/state, addresses, device names or private topology.
- Serials, volume identifiers or actual Wi-Fi settings.
- Addresses, location, people, a personal book inventory or reading history.
- Backups, logs, personal-use screenshots, real SQLite databases or sidecars.
- Books, third-party covers, fonts or themed wallpapers without redistribution rights.
- Conversations, agent settings or prompts containing private information.

The repository owner's public account name and GitHub metadata are necessarily visible. Commits use the account's public noreply identity, not a personal mailbox.

## Publication workflow

1. Create a clean folder separate from private backups.
2. Write new generic guides; use placeholders instead of copying and censoring production files.
3. Add only an explicit allowlist of expected files.
4. Review content, names and Git author/committer metadata before pushing.
5. Run `tools/check_publication.py` and a secret scanner. Automated checks are an extra defense, not a guarantee.
6. Do not reuse a Git history that has contained private data.

The checker blocks unexpected files, unreviewed binary content, email addresses, literal addresses, user-home paths, private keys and common token patterns. It does not look up real account secrets or access services. Report a match's file/category, not its secret value.

`.gitignore` is an additional barrier, not a removal mechanism for tracked files. Inspect actual commit contents and history.

## Public images

The checker permits three real captures and two labeled fictional demonstrations. The captures are OPDS, ZenPM and generic dashboard-navigation screens, visually reviewed and without textual metadata. The panel excludes its telemetry footer. The checker locks each image by hash: changing an image requires a new visual review before updating the allowlist. This does not replace human review.

No personal-library, Wi-Fi, authentication or private-state dashboard screens are included. The [screenshots guide](SCREENSHOTS.md) explains what each capture does and does not show.

Two additional layout demonstrations use only fictional data, are marked DEMO and are hash-locked. They must not be described as real screenshots. The public renderer does not read device files, credentials or telemetry.
