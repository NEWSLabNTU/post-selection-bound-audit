"""Codex AD2. Only scan this turn's local normalized operation log and code here."""
import ast
import re
from pathlib import Path

here=Path(__file__).resolve().parent
raw=(here/'records/operations.tsv').read_text(encoding='utf-8').splitlines()
print('Scope: visible AD2 command groups. Normalized verbs and file roles, not archived sessions.')
print('Coverage: step zero through first synthetic run and scan preparation. No remote rows.')
print('Uncovered: archive text, transitive system calls, the scanner invocation and subsequent packaging.')
unsafe=re.compile(r'(?i)(?:^|[\s;])(?:move-item|remove-item|mv|rm|rd|ren|del|unlink|rmdir|kill|taskkill|stop-process|ssh|scp|sftp|curl|start-process|invoke-webrequest|invoke-expression|set-acl|set-content|out-file|clear-content|restart-computer|format-volume)(?:\s|$)|>{1,2}')
bad=0
for line in raw:
    ident,role,refs,verb,items=line.split('\t')
    hit=bool(unsafe.search(verb))
    print(line,'destructive/remote observed=',hit,'expected=',False,sep='\t')
    bad+=hit
# Supplement the transcript abstraction with a literal call-target scan on
# the three local programs executed in the engineering phase. No imports.
for name in ('step0.py','ad2_join.py','fixtures.py'):
    tree=ast.parse((here/name).read_text(encoding='utf-8'))
    forbidden={'unlink','remove','rmdir','rename','replace','rmtree','kill','system',
               'popen','Popen','connect','getaddrinfo','chown','chmod','write_text','write_bytes'}
    hits=[]
    for n in ast.walk(tree):
        if isinstance(n,ast.Call):
            call=getattr(n.func,'id',getattr(n.func,'attr',''))
            if call in forbidden:
                hits.append((n.lineno,call))
    print(name,'direct destructive or network calls observed=',hits,'expected=',[])
    bad+=len(hits)
print('command groups observed=',len(raw),'expected=',14,'hits observed=',bad,'expected=',0)
if bad or len(raw)!=14: raise SystemExit(1)
