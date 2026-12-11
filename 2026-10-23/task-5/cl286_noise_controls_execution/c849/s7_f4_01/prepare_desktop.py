"""Create S7 tooling copies and a baseline using the unchanged journal producer."""
from pathlib import Path
import importlib.util,json,shutil,difflib,hashlib,sys
R=Path(__file__).resolve().parent;T5=R.parents[2];old=R.parent/'s6_f4_01'
for name in ('f4_guard.py','cl822_scope.py'):(R/name).write_bytes((old/name).read_bytes())
from f4_guard import install
install()
for rev in (11,12):
    source=T5/('cl286_noise_controls_execution/amendment04_revision%d_candidate/amendment04'%rev)
    dest=R/('journal_v%d/amendment04'%rev);dest.mkdir(parents=True)
    for name in ('cl286_controller.py','cl286_runtime.py'):(dest/name).write_bytes((source/name).read_bytes())
src=R/'journal_v12/amendment04/cl286_controller.py'
sys.path.insert(0,str(src.parent))
spec=importlib.util.spec_from_file_location('baseline_producer',src);CT=importlib.util.module_from_spec(spec);spec.loader.exec_module(CT)
raw=b'# Synthetic S7 access journal; no operational records\n'
for number in (1,2):
    receipt=dict(role='BASE'+str(number),seed='synthetic',freeze_sha256='0'*64,status='synthetic_baseline')
    raw+=CT.receipt_entry(raw,number,receipt,'synthetic-baseline-clock')
raw+=b'\n## Pending synthetic receipts\n\n## Notes\n'
(R/'SYNTHETIC_BASELINE.md').write_bytes(raw)
(R/'MALFORMED_BASELINE.md').write_bytes((old/'SYNTHETIC_BASELINE.md').read_bytes())
src=(old/'native_driver.py').read_text(encoding='utf-8')
new=src.replace('a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111','5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e')
new=new.replace("    assert a['driver_sha256']==sha(Path(__file__))", "    assert a['governing_sha256']=='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'\n    assert a['driver_sha256']==sha(Path(__file__))")
(R/'native_driver.py').write_text(new,encoding='utf-8')
(R/'NATIVE_S6_TO_S7.diff').write_text(''.join(difflib.unified_diff(src.splitlines(True),new.splitlines(True),fromfile='S6/native_driver.py',tofile='S7/native_driver.py')),encoding='utf-8')
(R/'BASELINE_S6_TO_S7.diff').write_text(''.join(difflib.unified_diff((old/'SYNTHETIC_BASELINE.md').read_text().splitlines(True),raw.decode().splitlines(True),fromfile='S6/malformed baseline',tofile='S7/producer baseline')),encoding='utf-8')
print(json.dumps(dict(generated_baseline_sha256=hashlib.sha256(raw).hexdigest(),producer_sha256=hashlib.sha256(src.encode()).hexdigest(),ssh_calls=0)))
