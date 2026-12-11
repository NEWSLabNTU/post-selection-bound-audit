from pathlib import Path
import zipfile,hashlib,json
workspace=Path(__file__).absolute().parents[1];target=workspace/'work/plot_deps';target.mkdir(parents=True,exist_ok=True)
audit=[]
for wheel in (workspace/'work/plot_wheels').glob('*.whl'):
    with zipfile.ZipFile(wheel) as z:
        for name in z.namelist():
            path=Path(name);assert not path.is_absolute() and '..' not in path.parts
        z.extractall(target)
    audit.append(dict(wheel=wheel.name,sha256=hashlib.sha256(wheel.read_bytes()).hexdigest()))
(target/'WHEEL_PROVENANCE.json').write_text(json.dumps(audit,indent=2))
print('ISOLATED_OFFLINE_PLOTTING_RUNTIME_READY')
