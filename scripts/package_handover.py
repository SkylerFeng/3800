"""Package source and presentation context without local credentials or runtime models."""
from pathlib import Path
import hashlib
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = 'AIAA3800_Handover/'


def main():
    files = {}
    for name in ['README.md', 'AGENTS.md', '.gitignore', '.env.example', 'pytest.ini']:
        path = ROOT / name
        if path.is_file():
            files[name] = path.read_bytes()
    for path in ROOT.glob('requirements*.txt'):
        files[path.name] = path.read_bytes()
    for folder in ['app', 'android', 'scripts', 'tests', 'docs', 'presentation']:
        for path in (ROOT / folder).rglob('*'):
            if (path.is_file() and not path.is_symlink()
                    and '__pycache__' not in path.parts
                    and path.suffix not in ('.pyc', '.class')
                    and not path.name.startswith('.~lock.')):
                files[path.relative_to(ROOT).as_posix()] = path.read_bytes()

    # These are evidence snapshots, not code authored by the software team.
    research = ROOT / 'artifacts/presentation/research'
    for name in ['hardware-metadata.json', 'syllabus.txt']:
        path = research / name
        if path.is_file():
            files['references/' + name] = path.read_bytes()
    for path in (research / 'hardware').glob('*'):
        if path.is_file():
            text = path.read_text()
            text = re.sub(r'(WIFI_(?:SSID|PASSWORD)\[\]\s*=\s*)"[^"]*"',
                          r'\1"REDACTED"', text)
            files['references/hardware/' + path.name] = text.encode()
    apk = ROOT / 'artifacts/android/3800-mobile.apk'
    if apk.is_file():
        files['mobile/3800-mobile.apk'] = apk.read_bytes()

    # Block accidental publication of configured secret values without printing them.
    secrets = []
    config = ROOT / '.env'
    if config.is_file():
        for line in config.read_text().splitlines():
            key, sep, value = line.partition('=')
            value = value.strip().strip('\"\'')
            if sep and any(x in key.upper() for x in ['KEY', 'PASSWORD', 'SECRET', 'TOKEN']) and len(value) >= 8:
                secrets.append(value.encode())
    for name, data in files.items():
        if any(secret in data for secret in secrets):
            raise RuntimeError('Configured credential found in package entry: ' + name)
        if re.search(rb'(?m)^-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----\r?$', data):
            raise RuntimeError('Private key found in package entry: ' + name)

    files['START_HERE.md'] = '''# AIAA 3800 handover bundle

Start with `docs/PROJECT_HANDOVER_FOR_PRESENTATION.md`, then open the English deck in `presentation/english/`. The course template is under `presentation/template/`. Source, tests and current work records are included for context. The `references/hardware/` files are a snapshot of the hardware teammate’s upstream work; Wi-Fi credentials have been removed. See `references/hardware-metadata.json` for the fixed upstream commit.

The three demo videos and member names have not been supplied. Video placeholders remain in the PPT. If available, `mobile/3800-mobile.apk` is the current development build; its signing key is excluded.

This bundle excludes `.env`, credentials, certificates, signing keys, models, Python environments, Android SDK/emulator data, Git internals and old Chinese decks. Refer to the project README to install dependencies; this is a source/presentation handover, not a preinstalled runtime. Live sensor and network availability must be checked separately.
'''.encode()
    manifest = {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())}
    files['CONTENTS_SHA256.json'] = (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode()
    output = ROOT / 'artifacts/delivery/AIAA3800_Project_and_Presentation_Handover_2026-11-29.zip'
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            archive.writestr(PREFIX + name, data)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        for name, digest in manifest.items():
            assert hashlib.sha256(archive.read(PREFIX + name)).hexdigest() == digest
    print(f'Created {output}: {len(files)} entries, {output.stat().st_size:,} bytes; ZIP and SHA-256 checks passed.')


if __name__ == '__main__':
    main()
