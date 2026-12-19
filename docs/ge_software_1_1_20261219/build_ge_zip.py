"""Audit's own reimplementation of build_backend.build_zip (does not import GeoEnclosure)."""
import sys, re
from pathlib import Path
from zipfile import ZipFile, ZipInfo
from hashlib import sha256
root = Path(sys.argv[1]); out_dir = Path(sys.argv[2])
version = re.search(r'__version__ = "([^"]+)"', (root/'geoenclosure/__init__.py').read_text()).group(1)
files = {f"geoenclosure/{p.name}": p.read_bytes() for p in sorted((root/'geoenclosure').glob('*.py'))}
lic = root/'LICENSE'
files['LICENSE'] = (lic if lic.is_file() else root.parent/'LICENSE').read_bytes()
for name in ("README.md", "API.md", "LEDGER_FORMAT.md", "pyproject.toml", "build_backend.py", "timing.py", "ESTIMATE_STAGE2.md"):
    files[name] = (root/name).read_bytes()
for p in sorted((root/'prereg').glob('*.jsonl')):
    files['prereg/'+p.name] = p.read_bytes()
path = out_dir / f"geoenclosure-{version}.zip"
with ZipFile(path, 'x') as z:
    for name, data in files.items():
        info = ZipInfo(name, (1980, 1, 1, 0, 0, 0)); info.create_system = 3; info.external_attr = 0o100644 << 16
        z.writestr(info, data)
print(sha256(path.read_bytes()).hexdigest(), path.name, path.stat().st_size)
