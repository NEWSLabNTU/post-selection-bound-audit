"""PC failure diagnosis. No execution of the candidate, no job, request or new package written."""
from pathlib import Path
import base64,hashlib,json,re,zlib
W=Path(__file__).resolve().parent
T=W.parents[1]
D=W/'requests07'
src=(W/'pack07.py').read_text(encoding='utf8')
files=json.loads(next(l[6:] for l in src.splitlines() if l.startswith('FILES=')))
rule=next(l for l in (T/files['port'][0]).read_text(encoding='utf8').splitlines() if l.startswith('DENY'))
deny=re.compile(rule.split('r"',1)[1].rsplit('"',1)[0])
def sha(b): return hashlib.sha256(b).hexdigest()
def hits(txt):
    return [(m.start(),m.group(),txt[max(m.start()-14,0):m.end()+14]) for m in deny.finditer(txt)]
with (W/'records/diagnose07.txt').open('x',encoding='utf8') as dst:
    def log(*line):print(*line,file=dst)
    log('source',sha((W/'pack07.py').read_bytes()),'original output',sha((W/'records/pack07.txt').read_bytes()))
    log('rule',rule)
    log('original output',next(l for l in (W/'records/pack07.txt').read_text(encoding='utf8').splitlines() if l.startswith('C denied words')))
    log('candidate filenames',sorted(p.name for p in D.iterdir()))
    params=json.loads((D/'K407_C01.pins.json').read_bytes())
    names={'base.json':T/files['cert'][0],'target.json':D/'K407_C01.json',
           'ledger_4090_s07_g0.py':D/'ledger_4090_s07_g0.py','EVAL_07_118_GPU0.json':D/'EVAL_07_118_GPU0.json',
           'judge_k4.py':T/files['judge'][0],'compare_ledgers.py':T/files['compare'][0],'k407.py':W/'k407.py'}
    raw={name:path.read_bytes() for name,path in names.items()}
    for k,b in raw.items():
        log(k,'observed',sha(b),'expected',params['files'][k],'plain text hits',hits(b.decode()))
    log('outer text excluding payload',hits(src.split('body="""',1)[1].split('"""',1)[0]))
    b=json.dumps([params,{k:base64.b64encode(v).decode() for k,v in raw.items()}],sort_keys=True).encode()
    coded=base64.b64encode(zlib.compress(b,9))
    log('payload JSON',len(b),sha(b),'base64',len(coded),sha(coded),'original base64 hits (0-based)',hits(coded.decode()))
    log('post resolution PC command scan through diagnostic creation. Input scope is this session only. Source literals excluded.')
    with Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb') as stream:
        for i,line in enumerate(stream,1):
            if i<=11987 or b'"response_item"' not in line[:180] or not line.endswith(b'\n'):continue
            row=json.loads(line)
            a=row.get('payload',{})
            if a.get('type') not in ('custom_tool_call','function_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            cmd=s.split('String.raw')[0]
            log(i,row['timestamp'],sha(s.encode()),'hits',re.findall(r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b',cmd))
