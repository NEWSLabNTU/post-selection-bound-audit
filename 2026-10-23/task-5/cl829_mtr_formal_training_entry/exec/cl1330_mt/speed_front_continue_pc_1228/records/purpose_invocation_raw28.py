from pathlib import Path
import sys,json,hashlib
p=Path(__file__).resolve()
d=p.parent
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')

with (d/'purpose_invocation_raw28.txt').open('x',encoding='utf8') as f:
    def raw(*x):print(*x,file=f,flush=True)
    raw('script observed',hashlib.sha256(p.read_bytes()).hexdigest(),'expected',sys.argv[1])
    raw('current Codex thread',sid,'earlier command metadata only')
    with session.open('rb') as h:
        for i,b in enumerate(h,1):
            if i>=35810:break
            if i<34900 or b'"response_item"' not in b[:132] or not any(t in b for t in (b'scope_front28',b'store(\\\"mhome\\\"',b"store('mhome'",b'866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f')):continue
            o=json.loads(b)['payload']
            if o.get('type') not in ('function_call','custom_tool_call','function_call_output','custom_tool_call_output'):continue
            t=o.get('input',o.get('output',o.get('arguments','')))
            if type(t)!=str:continue
            for ln in t.replace('\\r\\n','\n').splitlines():
                if 'scope_front28' in ln or '866f417fbf46f7a04ed478e0709f5871d160fe5d3a195e6d107df4da1eebf57f' in ln or "store('mhome'" in ln or 'store("mhome"' in ln:
                    if len(ln)<350 and not any(w in ln.lower() for w in ('private','sealed','restricted')):
                        raw(i,o.get('type'),ln)
    raw('after observed',hashlib.sha256(p.read_bytes()).hexdigest(),'expected',sys.argv[1])
