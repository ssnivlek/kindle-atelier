"""Conservative public-file allowlist + common sensitive-data checks.

No network, credential lookup or value printing. Not a replacement for review.
"""
from pathlib import Path
import re
import hashlib
import struct
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    '.gitignore', 'LICENSE', 'README.md', 'README.pt-BR.md',
    'ACKNOWLEDGMENTS.md', 'ACKNOWLEDGMENTS.pt-BR.md',
    'CONTRIBUTING.md', 'CONTRIBUTING.pt-BR.md',
    'docs/COMPATIBILITY.md', 'docs/MANUAL.md', 'docs/LIBRARY.md',
    'docs/AI-WORKFLOW.md', 'docs/NETWORK-AND-PANEL.md',
    'docs/VALIDATION.md', 'docs/PRIVACY.md',
    'profiles/paperwhite4.json', 'profiles/basic2022.json',
    'examples/callable_handler.lua', 'examples/book_filter.py',
    'tools/check_publication.py', 'tools/validate_profiles.py',
    'docs/PARITY-AND-MAINTENANCE.md', 'docs/SCREENSHOTS.md',
    'assets/screenshots/opds-catalogs.png',
    'assets/screenshots/zenpm-catalog.png',
    'assets/screenshots/panel-remote.png',
}
EXPECTED.update({
    'docs/en/AI-WORKFLOW.md',
    'docs/en/COMPATIBILITY.md',
    'docs/en/LIBRARY.md',
    'docs/en/MANUAL.md',
    'docs/en/NETWORK-AND-PANEL.md',
    'docs/en/PARITY-AND-MAINTENANCE.md',
    'docs/en/PRIVACY.md',
    'docs/en/SCREENSHOTS.md',
    'docs/en/VALIDATION.md',
})
EXPECTED.update({'docs/BUILD-THIS-SETUP.md', 'docs/en/BUILD-THIS-SETUP.md',
                 'examples/render_demos.py', 'assets/demos/dashboard-home-demo.png',
                 'assets/demos/library-grid-demo.png'})
REVIEWED_PNG = {
    'assets/demos/library-grid-demo.png': '6ecfeb32565bdab5c5801d333c3882d722736ee0f538a15e7df64d9fc4f0b6d8',
    'assets/demos/dashboard-home-demo.png': '9d0247549e64b61e72234b69d1d9977bda195ac1b436d14d24fceeef62987b72',
    'assets/screenshots/panel-remote.png': '0d73a5ed8e195cf87b37c2b5fd58927e9f7e46f5fade5546411ca621121bdefe',
    'assets/screenshots/opds-catalogs.png': '473beac64bfa79b3f1403be1b165cc8f4052763b5f2dcdce77510e79ea40a2c2',
    'assets/screenshots/zenpm-catalog.png': '739d0c40c177bf4513c3dd61863408a87c4a0d2abb983b03852b14a34237ddbb',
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
    if name in REVIEWED_PNG:
        if hashlib.sha256(raw).hexdigest() != REVIEWED_PNG[name]:
            issues.append((name, 'image changed since visual privacy review'))
        if not raw.startswith(b'\x89PNG\r\n\x1a\n'):
            issues.append((name, 'not PNG'))
        else:
            pos = 8
            while pos + 12 <= len(raw):
                size = struct.unpack('>I', raw[pos:pos + 4])[0]
                chunk = raw[pos + 4:pos + 8]
                if chunk not in {b'IHDR', b'IDAT', b'IEND'}:
                    issues.append((name, 'unreviewed PNG metadata or ancillary chunk'))
                pos += size + 12
            if pos != len(raw):
                issues.append((name, 'malformed PNG or trailing bytes'))
        continue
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
print(f'PASS: {len(found)} allowlisted files, including {len(REVIEWED_PNG)} hash-locked reviewed PNGs; no configured privacy matches')
