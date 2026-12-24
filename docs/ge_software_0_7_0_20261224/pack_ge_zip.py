# Build the package ZIP exactly as build_backend.build_zip does, without importing the package (audit's helper).
# usage: python3 -I pack_ge_zip.py <package_dir> <out.zip>
import hashlib,pathlib,sys
from zipfile import ZipFile,ZipInfo
R,o=map(pathlib.Path,sys.argv[1:3]); F={f'geoenclosure/{p.name}':p.read_bytes() for p in sorted((R/'geoenclosure').glob('*.py'))}
for n in ('LICENSE','README.md','API.md','LEDGER_FORMAT.md','CHANGELOG.md','pyproject.toml','build_backend.py','timing.py','ESTIMATE_STAGE2.md'): F[n]=(R/n).read_bytes()
for p in sorted((R/'prereg').glob('*.jsonl')): F['prereg/'+p.name]=p.read_bytes()
with ZipFile(o,'w') as z:
    for n,d in F.items():
        i=ZipInfo(n,(1980,1,1,0,0,0)); i.create_system=3; i.external_attr=0o100644<<16; z.writestr(i,d)
b=o.read_bytes(); print(hashlib.sha256(b).hexdigest(),len(b),o.name)
