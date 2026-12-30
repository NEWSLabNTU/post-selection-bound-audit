"""Raw values from the source locator only."""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
d=Path(__file__).resolve().parent
p=(d/'records/sources.txt').read_text('utf8').splitlines()[9].split()[0]
print('source locator',(d/'intake_n.py').read_text('utf8').splitlines()[17])
print('raw input',p,'prefix',p[:3],p.startswith('cl_'))
print('original resolved',d.parent/p,(d.parent/p).is_file())
print('actual T5',d.parent.parent/p,(d.parent.parent/p).is_file())
print('dispatch line',next(x for x in (d.parent.parent/'cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md').read_text('utf8').splitlines() if x.startswith('C1800 | sha | ')))
print('first output',(d/'records/intake.txt').read_text('utf8').splitlines()[-1])
print('source names',[x.split()[0] for x in (d/'records/sources.txt').read_text('utf8').splitlines()])
print('task work files',[p.name for p in (d/'records').iterdir()])
