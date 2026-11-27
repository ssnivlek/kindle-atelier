# The same outcome with AI assistance

**English** · [Português (Brasil)](../AI-WORKFLOW.md) · [Home](../../README.md)


An AI agent can assist inventory, preference comparison and validation. It does not replace compatibility checks or physical tests. The [manual route](MANUAL.md) does not require an AI account.

## Private preparation

Keep backups and inventories in a private folder outside any public repository. Give the agent only the necessary access and clear instructions. Authenticate through normal local client mechanisms, not saved prompts or public files.

## Generic starting prompt

```text
Configure an already-jailbroken Kindle with KOReader and SimpleUI.
First identify model, firmware, architecture and USB volume.
Inspect existing configuration before modifying it.
Preserve books, annotations and reading progress.
Use compatible official releases; prefer USB for preparation.
Use a 3-column by 2-row cover grid with title, author and progress,
a flat library, author/series/subject tabs and real covers.
Keep comics in a separate profile and wallpapers outside the library.
Do not copy network identities or accounts from another device.
Provide real evidence; do not present simulations as Kindle runtime tests.
```

## Working with two models

Provide these public declarative profiles, not someone else's full backup. Request an allowlist of shareable preferences: font, size, spacing, margins, pagination and gestures without private paths/actions. Preserve later individual adjustments.

If parallel agents are used, divide ownership: library, interface and network/power. **Only one owner restarts the application.** Agents must not simultaneously edit the same database or launch KOReader.

## Evidence to request

- Hash-verified copies without printing private files.
- Checked sample metadata including a real cover image.
- A local six-book/author screenshot, kept private.
- Open Collections, catalogs and store; test reading and page turns.
- Close/reopen the cover and verify both the sensor event **and** returned interface.
- Where applicable, reconnect the private network after suspend.

For patch reloads, wait for both the reader process **and its old launcher wrapper** to finish before starting exactly one fresh instance. Late wrapper cleanup can interfere with the next launch.

## Generic publication prompt

```text
Write fresh generic documentation in an isolated folder.
Do not copy backups, logs, databases, credentials, network state,
books, history, personal screenshots or real device settings.
Include manual instructions, placeholder examples and verified limitations.
Review every file, filename, Git identity and commit before publishing.
Use only explicitly reviewed generic UI captures, with no private data or metadata.
```

Never publish conversation transcripts. The public material should explain the method, not reconstruct the users' lives. See the [privacy checklist](PRIVACY.md).
