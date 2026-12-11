from pathlib import Path
import zipfile
workspace=Path(__file__).absolute().parents[1];target=workspace/'work/kaleido010';target.mkdir(parents=True,exist_ok=True)
for wheel in (workspace/'work/plot_wheels_v010').glob('*.whl'):
    with zipfile.ZipFile(wheel) as z:
        for name in z.namelist():
            path=Path(name);assert not path.is_absolute() and '..' not in path.parts
        z.extractall(target)
print('KALEIDO_010_READY')
