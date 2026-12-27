"""Scan this Codex turn's visible tool inputs. No private reasoning or external logs."""
import json,re,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
R=D/'records'
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
print('Own turn first tool ordinal 2941. Through scan invocation only, including JS source that writes files. No prior turns.')
print('ordinal SHA256 of visible tool input, lexical candidates and classification')
calls=[]
with src.open('rb') as fh:
    for b in fh:
        if b'"ordinal":' not in b:continue
        rec=json.loads(b)
        i=rec.get('ordinal',0)
        if i<2941 or rec.get('type')!='response_item':continue
        a=rec['payload']
        if a.get('type')=='custom_tool_call':
            q=a.get('input','')
            calls.append(i)
            hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
            kind='tooling' if ('apply_patch' in q or 'add15' in q or 'audit.py' in q or 'scan.py' in q) else 'source inspection / context'
            print(i,hashlib.sha256(q.encode()).hexdigest(),repr(hits),kind)
            if i==2965:(R/'display_first_input.txt').write_text(q,encoding='utf-8')
        if a.get('type')=='custom_tool_call_output' and i in (2968,2975):
            with (R/('visible_%s.txt'%i)).open('x',encoding='utf-8') as f:
                f.write(str(a.get('output','')))
print('Scanned',len(calls),'range',calls[0],calls[-1])
print('Search is lexical, including source snippets. No interpretation of dynamic code. Cross-check against manual premise list. Excludes final handoff writing, digest, commit gate and receipt inspection after this cutoff.')
