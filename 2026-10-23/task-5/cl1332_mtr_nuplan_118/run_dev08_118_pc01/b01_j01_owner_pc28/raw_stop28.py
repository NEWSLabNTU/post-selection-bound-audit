"""Original PC-only stop: display raw values only, no replay or correction."""
from pathlib import Path
import os,contextlib,sys,hashlib
W=Path(__file__).resolve().parent
def lines(path,nums):
    a=path.read_bytes().splitlines(keepends=True)
    for i in nums:print(path.name,i,repr(a[i-1]))
with (W/'records/raw_stop28.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out):
    print('script',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print('platform',sys.platform,'os.linesep',repr(os.linesep))
    raw=(W/'records/synthetic_clean/judgment.json').read_bytes()
    print('original synthetic bytes',len(raw),'SHA256',hashlib.sha256(raw).hexdigest())
    print('original counts',dict(CR=raw.count(b'\r'),LF=raw.count(b'\n'),CRLF=raw.count(b'\r\n')))
    print('first 3 raw lines',[(i+1,repr(a[:32]),repr(a[-4:])) for i,a in enumerate(raw.splitlines(keepends=True)[:3])])
    print('final 6 raw bytes',repr(raw[-6:]))
    print('original PC child stderr bytes',(W/'records/synthetic_clean/stderr.txt').stat().st_size)
    lines(W.parents[2]/'cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py',[47,48,49])
    lines(W/'PENDING_J01.sh',[144,145,146,147,148,349,350])
    for file,fragment in [('test28.py',b".save((base/'judgment.json')"),('bridge28.py',b'G.new_json('),('records/test28.txt',b'clean call/rc observed')]:
        for i,s in enumerate((W/file).read_bytes().splitlines(keepends=True),1):
            if fragment in s:print(file,i,repr(s))
