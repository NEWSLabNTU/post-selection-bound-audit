from pathlib import Path
import hashlib
import json
import zipfile

root=Path(__file__).absolute().parents[1]
wheel=next((root/'work/torch_wheels').glob('torch-2.7.1*win_amd64.whl'))
runtime=root/'work/torch271';runtime.mkdir(exist_ok=True)
with zipfile.ZipFile(wheel) as z:
    for name in z.namelist():
        p=Path(name)
        assert not p.is_absolute() and '..' not in p.parts
    z.extractall(runtime)
dataset=root/'work/objective_snapshot';dataset.mkdir(exist_ok=True)
with zipfile.ZipFile(root/'work/objective_cpu_features_snapshot.zip') as z:
    manifest=json.loads(z.read('SHA256_MANIFEST.json'))
    for name,expected in manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==expected
    assert len(manifest)==1000
    for name in z.namelist():
        p=Path(name);assert not p.is_absolute() and '..' not in p.parts
    z.extractall(dataset)
with zipfile.ZipFile(root/'outputs/cross_backbone_selector_results_v2.zip') as z:
    manifest=json.loads(z.read('SHA256_MANIFEST.json'))
    for name,expected in manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==expected
    for name in z.namelist():
        if name.startswith('gains/') or (name.startswith('training/') and (name.endswith('ranker.pt') or '/scores/' in name)):
            p=Path(name);assert not p.is_absolute() and '..' not in p.parts
            z.extract(name,dataset/'formal_reference')
print('FROZEN_DATASET_AND_PINNED_CPU_RUNTIME_READY')
