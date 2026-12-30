"""Raw local view diagnosis, 29N. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
with (W/'records/diag_view_7760.txt').open('x',encoding='utf8') as f:
    def out(*x):print(*x,file=f,flush=True)
    out('self observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
    out('raw session',src)
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as m:
        at=m.find(b'P06_08_P09_NEXT_29N.md')
        out('anchor',at)
        m.seek(m.rfind(b'\n',0,at)+1)
        wanted=None
        while m.tell()<len(m):
            pos=m.tell()
            s=m.readline()
            if b'response_item' not in s[:200] or not s.endswith(b'\n'):continue
            p=json.loads(s)['payload']
            body=str(p.get('input',p.get('arguments','')))
            if wanted is None and 'd.C7760[0]' in body and 'let show=eval' in body and 'Object.entries(d)' in body:
                wanted=p.get('call_id')
                out('raw call',pos,wanted,body)
                (W/'records/view_7760_original.js').open('x',encoding='utf8',newline='\n').write(body)
            elif wanted and p.get('call_id')==wanted and 'output' in p:
                out('raw result',pos,wanted,str(p['output'])[-280:])
                (W/'records/view_7760_first.jsonl').open('xb').write(s)
                break
    out('held key map from session',["undefined",[[7760,5490,15,"安装出处"]],["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md","73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"]])
    for j,x in enumerate((W/'HANDOFF_FIELD_29N_r2.md').read_text(encoding='utf8').splitlines(),1):
        if x.startswith(('C7760 |','C5490 |')):out(j,x)
    out('self observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
