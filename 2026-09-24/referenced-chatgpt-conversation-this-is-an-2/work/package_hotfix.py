from pathlib import Path
import zipfile
import shutil

root = Path(__file__).resolve().parent.parent
source = root/'work'/'Real-Skillformer-Master'
out = root/'outputs'
names = ['diagnostics/extract.py', 'diagnostics/model.py',
         'diagnostics/tests/test_diagnostics.py', 'diagnostics/LOCAL_PIPELINE_FIX.md']
path = out/'SkillFormer_Local_Pipeline_Fix.zip'
with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
    for name in names:
        archive.write(source/name, name)
with zipfile.ZipFile(path) as archive:
    assert archive.testzip() is None
shutil.copyfile(source/'diagnostics/LOCAL_PIPELINE_FIX.md', out/'本地流程修复说明.md')
print(path)
print('Files:', len(names), 'Bytes:', path.stat().st_size)
