from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def check(k,x,y):
    print(k,x,'expected',y,flush=True)
    if x!=y: raise RuntimeError(k)
for name,h in [["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r8_MERGED_FINAL.md","3383d392790f93f9e19f37b171481d7ec0b84e7505d0ff9070ba870f0c9702d2"],["cl_mainline_private_20261226/cl_dg_1227/JUDGEMENT_CODEX_DIRECTION_AND_MENU_20261227.md","4d8f4b1d481d50d817a478034fa4c55ddcbf49c50c7930c05c0ecd4a84029226"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_THREE_TABLES.md","beaa5ec03db9c55361724e53c7e043ec0d54a51ef938d297db7a41801e3877ba"],["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_PRELOOK_SEVEN_REPRESENTATIVES_20261227.md","2164e7e79a5d14d0a6b84f8adf03e4a673d8d5246ea51403d56c6beb510db32d"]]:
    p=Path(name)
    c=p.with_name('CLAIMS_'+p.stem+'.txt')
    check(str(c),c.is_file(),True)
    lines=c.read_text(encoding='utf-8-sig').strip().splitlines()
    check('claims',lines[-1],'RESULT: PASS')
    check('binding',next(x for x in lines[:4] if 'sha256 after fill:' in x).split('sha256 after fill:')[-1].strip(),h)
    check(str(p),sha256(p.read_bytes()).hexdigest(),h)
    print('doc lines',len(p.read_text(encoding='utf-8-sig').splitlines()),'receipt sha',sha256(c.read_bytes()).hexdigest())
print('RESULT: PASS')