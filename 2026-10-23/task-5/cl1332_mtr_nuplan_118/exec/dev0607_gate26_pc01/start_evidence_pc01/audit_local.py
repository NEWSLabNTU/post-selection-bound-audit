"""Scan current Codex session calls only. Record dependencies, never execute extracted text."""
import ast,re,json,hashlib
from pathlib import Path
h=Path(__file__).resolve().parent
source=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
sha=lambda data:hashlib.sha256(data).hexdigest()
rx=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (h/'records/audit01.txt').open('x',encoding='utf8') as out:
    def log(*a):print(*a,file=out)
    log('tools only since 2026-12-26T07:50Z',source,rx)
    total=count=0
    with source.open('rb') as f:
        for raw in f:
            if b'"response_item"' not in raw[:180] or b'function_call"' not in raw[:240] and b'tool_call"' not in raw[:240]:continue
            m=json.loads(raw)
            a=m['payload']
            if m['timestamp']<'2026-12-26T07:50:00' or a['type'] not in ('custom_tool_call','function_call'):continue
            t=str(a.get('input',a.get('arguments','')))
            found=re.findall(rx,t.split('String.raw')[0])
            log(m['ordinal'],m['timestamp'],a['name'],sha(t.encode()),found)
            total+=1
            count+=len(found)
    log('calls',total,'lexical hits',count,'JS wrappers, code edits and calls after this scan need manual check')
    for name in ['witness.py','compose.py','single_check.py','audit_local.py']:
        data=(h/name).read_bytes()
        funcs=[(n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(data)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('open','write','write_bytes','mkdir','unlink','remove','rmdir','system','run','Popen','rename','replace','exec','eval','read_bytes')]
        log('tool',name,sha(data),funcs)
    for name in ('compose01.txt','single01.txt'):
        rows=(h/'records'/name).read_text(encoding='utf8').splitlines()
        log('premise',name,sha((h/'records'/name).read_bytes()),'comparisons',sum(' observed ' in r and ' expected ' in r for r in rows))
        for row in rows:
            if name=='compose01.txt' and '.in observed ' in row:log('premise deployment',row)
    for n in ['START_PLAN.md','records/mock_start.json','outer.in','01_s06_f3.in','02_s06_score.in','03_s07_f3.in','04_s07_score.in']:
        log('premise',n,sha((h/n).read_bytes()))
