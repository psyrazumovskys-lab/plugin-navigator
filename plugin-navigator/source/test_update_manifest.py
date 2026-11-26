"""Release consistency: the update channel must announce the build we ship.

This suite exists because 3.28.0 shipped a manifest whose version equalled the
installed one, so "Check for updates" always answered "up to date" no matter
how often the app was rebuilt.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURRENT = ROOT / 'current'
SRC = ROOT / 'source'

build_py = (SRC / 'build_plugin_navigator.py').read_text(encoding='utf-8')
VERSION = re.search(r"APP_VERSION='([0-9.]+)'", build_py).group(1)

manifest = json.loads((CURRENT / 'latest.json').read_text(encoding='utf-8'))

# 1. Manifest, app build and Neutralino shell carry one version.
assert manifest['schema'] == 'plugin-navigator-update'
assert manifest['version'] == VERSION, (manifest['version'], VERSION)
neutralino = json.loads((SRC / 'Plugin_Navigator_Windows_Source' / 'neutralino.config.json').read_text(encoding='utf-8'))
assert neutralino['version'] == VERSION, (neutralino['version'], VERSION)

# 2. Release date matches the Windows builder.
windows_py = (SRC / 'build_windows.py').read_text(encoding='utf-8')
release_date = re.search(r'RELEASE_DATE\s*=\s*"([0-9-]+)"', windows_py).group(1)
assert manifest['released'] == release_date, (manifest['released'], release_date)
notes = re.search(r'UPDATE_NOTES = \[(.*?)\]', windows_py, re.S).group(1)
assert manifest['notes'] == re.findall(r'"([^"]+)"', notes), 'manifest notes differ from build_windows.py'

# 3. Every advertised archive exists locally with the published size and hash.
assets = [
    ('windows', manifest['windows']['zip']),
    ('macos', manifest['macos']['zip']),
    ('macos-launcher', manifest['macos']['launcher']['zip']),
]
for label, asset in assets:
    path = CURRENT / asset['name']
    assert path.exists(), f'{label}: missing {path.name}'
    data = path.read_bytes()
    assert len(data) == asset['size'], f'{label}: size {len(data)} != {asset["size"]}'
    digest = hashlib.sha256(data).hexdigest()
    assert digest == asset['sha256'], f'{label}: sha256 mismatch'
    assert VERSION in asset['name'], f'{label}: archive name does not carry {VERSION}'
    assert 'drive.google.com' in asset['url'] and 'id=' in asset['url'], f'{label}: no channel URL'

assert manifest['notes'], 'empty release notes'
assert manifest.get('downloadPage', '').startswith('https://'), 'download page missing'

# 4. The single-file HTML, its versioned copy and the Windows resource copy agree.
html_name = 'Plugin_Navigator_Full.html'
base = (CURRENT / html_name).read_bytes()
assert base == (CURRENT / f'Plugin_Navigator_Full_v{VERSION}.html').read_bytes(), 'versioned HTML differs'
assert base == (SRC / 'Plugin_Navigator_Windows_Source' / 'resources' / 'index.html').read_bytes(), 'Windows resources HTML differs'

# 5. The updater decides availability in one place, and that place is tested.
runtime = (SRC / 'app_runtime.js').read_text(encoding='utf-8')
assert 'function updateStatusFor(' in runtime
assert 'updateStatusFor(version, currentVersion())' in runtime, 'checkForUpdates bypasses updateStatusFor'
assert 'window.PN_UPDATE_STATUS = updateStatusFor;' in runtime
assert 'compareVersions(version, currentVersion()) <= 0' not in runtime

# 6. The fixed Drive file id of the manifest must stay in the shipped HTML.
manifest_id = '1-lHfa-c662btVL5ql7Q75Q5xsGp_Ups3'
assert manifest_id in base.decode('utf-8'), 'shipped HTML lost the manifest file id'

print(json.dumps({
    'status': 'PASS',
    'version': VERSION,
    'assets': len(assets),
    'notes': len(manifest['notes']),
    'manifestId': manifest_id,
}, ensure_ascii=False))
