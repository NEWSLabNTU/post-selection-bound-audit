"""Current Codex rollout, calls only. No execution of extracted contents."""
from pathlib import Path
import re,json,hashlib,ast
p=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
here=Path(__file__).resolve().parent
R=here/'records'
sha=lambda b:hashlib.sha256(b).hexdigest()
pattern=r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (R/'scan01.txt').open('x',encoding='utf8') as out:
    def emit(*a):print(*a,file=out)
    emit('source',p,'from 2026-12-26 07:27 UTC, tool calls only through scan start')
    emit('search',pattern)
    count=hits=0
    with p.open('rb') as stream:
        for raw in stream:
            if b'"response_item"' not in raw[:180] or b'tool_call"' not in raw[:250] and b'function_call"' not in raw[:250]: continue
            m=json.loads(raw)
            if m['timestamp']<'2026-12-26T07:27:00': continue
            a=m['payload']
            if a.get('type') not in ('custom_tool_call','function_call'):continue
            text=a.get('input',a.get('arguments',''))
            if not isinstance(text,str):text=str(text)
            kind='call'
            if 'eval(load(' in text and "'add'" in text or 'tools.apply_patch(' in text or 'eval(load("add"))' in text:
                kind='edit'
            trial=text if kind=='call' else text.split('String.raw')[0]
            found=re.findall(pattern,trial)
            count+=1
            hits+=len(found)
            emit(m.get('ordinal'),m['timestamp'],a.get('name'),kind,sha(text.encode()),'matches',found,'heads',re.findall(r'\b(?:Get|Test|Select|New|ConvertFrom|Where|ForEach|Format)-[a-zA-Z]+',trial)[:16])
    emit('call records',count,'lexical matches',hits,'not expanded JS, not OS tracing; edits and aliases need manual review')
    for name in ('extract_schema.py','prepare.py','desk.py','synthetic.py','scan26.py'):
        data=(here/name).read_bytes()
        calls=[(n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(data)) if isinstance(n,ast.Call) and ast.unparse(n.func).split('.')[-1] in ('open','write','write_bytes','mkdir','unlink','remove','rmdir','system','run','Popen','rename','replace','exec','eval')]
        emit('tool',name,sha(data),calls)
    for name in ('prepare01.txt','synthetic01.txt'):
        rows=(R/name).read_text(encoding='utf8').splitlines()
        emit(name,'comparison lines',sum(' observed ' in x and ' expected ' in x for x in rows),'end',rows[-1])
        for x in rows:
            if x.startswith('source '):emit('premise',x[7:])
    emit('inventory of PC writes before report, binding list and gate')
    for f in [here/'PLAN26.md',here/'PACK.sha256',R/'source_lookup_01.txt',R/'schema02.txt',R/'prepare01.txt',R/'synthetic01.txt']+sorted((here/'review').glob('*.in')):
        emit(sha(f.read_bytes()),f.relative_to(here))
