"""Conservative public-file allowlist + common sensitive-data checks.

No network, credential lookup or value printing. Not a replacement for review.
"""
from pathlib import Path
import re
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    '.gitignore', 'LICENSE', 'README.md',
    'docs/COMPATIBILITY.md', 'docs/MANUAL.md', 'docs/LIBRARY.md',
    'docs/AI-WORKFLOW.md', 'docs/NETWORK-AND-PANEL.md',
    'docs/VALIDATION.md', 'docs/PRIVACY.md',
    'profiles/paperwhite4.json', 'profiles/basic2022.json',
    'examples/callable_handler.lua', 'examples/book_filter.py',
    'tools/check_publication.py', 'tools/validate_profiles.py',
}
RULES = {
    'email address': r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}',
    'IPv4 literal': r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])',
    'private key block': r'-----BEGIN (?:OPENSSH |RSA |EC |DSA )?PRIVATE KEY-----',
    'common token': r'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|tskey-[A-Za-z0-9-]{15,}|sk-[A-Za-z0-9_-]{20,})',
    'user home path': r'/(?:home|Users)/[A-Za-z0-9_.-]+/',
    'Kindle serial-like identifier': r'\bG[0-9A-Z]{15}\b',
}
issues = []
found = set()
for p in ROOT.rglob('*'):
    relative = p.relative_to(ROOT)
    if '.git' in relative.parts or '__pycache__' in relative.parts:
        continue
    if p.is_symlink():
        issues.append((str(relative), 'symlink'))
        continue
    if not p.is_file():
        continue
    name = relative.as_posix()
    found.add(name)
    if name not in EXPECTED:
        issues.append((name, 'not on public allowlist'))
        continue
    raw = p.read_bytes()
    try:
        content = raw.decode('utf-8')
    except UnicodeDecodeError:
        issues.append((name, 'non-text file'))
        continue
    if b'\0' in raw:
        issues.append((name, 'binary data'))
    for category, pattern in RULES.items():
        if re.search(pattern, content):
            issues.append((name, category))
for missing in sorted(EXPECTED - found):
    issues.append((missing, 'missing expected public file'))
if (ROOT / '.git').exists():
    result = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True)
    for name in result.stdout.decode().split('\0'):
        if name and name not in EXPECTED:
            issues.append((name, 'unexpected tracked file'))
if issues:
    for name, category in issues:
        print(f'BLOCK: {name}: {category}')
    sys.exit(1)
print(f'PASS: {len(found)} allowlisted text files; no matches in configured privacy checks')
