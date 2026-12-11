from pathlib import Path
import zipfile,json,hashlib
root=Path(__file__).absolute().parents[1];dest=root/'work/nested_assets'
with zipfile.ZipFile(root/'work/nested_selector_frozen_assets.zip') as z:
    checks=json.loads(z.read('SHA256_MANIFEST.json'))
    for name,h in checks.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
    for name in z.namelist():
        p=Path(name);assert not p.is_absolute() and '..' not in p.parts
    z.extractall(dest)
print('FROZEN_NESTED_ASSETS_VERIFIED',len(checks))
