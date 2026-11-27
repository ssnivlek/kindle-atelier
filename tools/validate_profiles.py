"""Check declarative profiles and the illustrative path policy; no device access."""
import importlib.util
import json
from pathlib import Path
r = Path(__file__).resolve().parents[1]
for p in sorted((r / 'profiles').glob('*.json')):
    data = json.loads(p.read_text())
    assert data['kind'] == 'declarative-reference-not-importable'
    assert data['library']['columns'] * data['library']['rows'] == 6
    assert data['library']['home'] == 'flat-readable-books'
    assert data['wallpaper'] == {'width': 1072, 'height': 1448, 'mode': 'grayscale', 'rotation': 'native-koreader'}
    assert data['comics']['separate_from_text_profile']
    assert data['private_network']['identity_per_device']
    assert not data['private_network']['configuration_in_repository']
    assert data['text_reading']['preserve_per_book_overrides']
    print(p.name + ': PASS')
spec = importlib.util.spec_from_file_location('book_filter', r / 'examples/book_filter.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
for path, expected in [('/mnt/us/documents/Example.epub', True),
                       ('/mnt/us/documents/Example.cbz', True),
                       ('/mnt/us/screensavers/Example.pdf', False),
                       ('/mnt/us/ZenPM/Example.txt', False),
                       ('/mnt/us/documents/Example.sdr/notes.txt', False),
                       ('/mnt/us/documents/Example.kfx', False)]:
    assert module.candidate(path) == expected
print('Path policy: PASS; these checks are not device runtime tests')
