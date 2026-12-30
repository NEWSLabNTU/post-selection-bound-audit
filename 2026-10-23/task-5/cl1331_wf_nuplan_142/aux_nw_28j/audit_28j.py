"""Check the captured Codex 28J tool transcript and its explicit file set."""
import ast
import hashlib
import json
import re
from pathlib import Path

work = Path(__file__).resolve().parent
t5 = work.parents[1]
base = work.relative_to(t5).as_posix() + '/'
doc = json.loads((work / 'records/commands_28j.json').read_text(encoding='utf-8-sig'))
prohibited = re.compile(
    r'(?i)(?:^|[;\n|&{])\s*(?:sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|rename-item|'
    r'clear-content|set-content|copy-item|kill|stop-process|ssh|scp|sftp|curl|invoke-webrequest|'
    r'invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
risk = set('remove unlink rmdir rmtree move rename system kill Popen run socket connect '
           'write_bytes write_text send exec eval'.split())


def match(name, observed, expected):
    print(name, 'observed=', observed, 'expected=', expected, flush=True)
    if observed != expected:
        raise RuntimeError(name)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


print(doc['source'])
print('audit tool', digest(Path(__file__)), 'input', digest(work/'records/commands_28j.json'))
match('claim sequence', [d['id'] for d in doc['docs']], ['C'+str(i) for i in range(301,344)])
by_id = {}
for entry in doc['docs']:
    n, path = entry['id'], entry['path']
    raw = (t5/path[3:]).read_bytes()
    match(n+' '+entry['type']+' '+path, hashlib.sha256(raw).hexdigest(), entry['sha'])
    by_id[n] = entry['sha']
    if n in ('C302','C307','C309','C311','C317'):
        lines = raw.decode('utf-8-sig').splitlines()
        match(n+' fill', lines[1], 'draft sha256 after fill: '+by_id['C'+str(int(n[1:])-1)])
        match(n+' last', lines[-1], 'RESULT: PASS')
for skill, expected in doc['skills']:
    match('工具 '+skill, digest(Path.home()/'.codex/skills'/skill/'SKILL.md'), expected)

match('commands', len(doc['commands']), 29)
streams = []
for row in doc['commands']:
    raw = doc['preambles'][row['preamble']] + row['cmd']
    hits = [m.group().strip() for m in prohibited.finditer(raw)]
    out = 'Out-File' in raw
    if out:
        streams.append(row['ordinal'])
    match('command '+str(row['ordinal'])+' exit, suspect, safe output',
          [row['exit'], hits, not out or '-NoClobber' in raw], [0, [], True])
match('output calls',streams,[24])
match('output file',doc['output'],base+'records/verify_28j.txt')
match('new patch targets',len(set(doc['edits'])),6)
for f in doc['edits']:
    match('addition '+f,(t5/f).resolve().is_relative_to(work),True)
    if f.endswith('.py'):
        tree = ast.parse((t5/f).read_bytes())
        calls = [getattr(n.func, 'attr',getattr(n.func, 'id','')) for n in ast.walk(tree)
                 if isinstance(n,ast.Call)]
        match('sensitive calls '+f,sorted(set(calls)&risk),[])
print('Scope: shell command heads, patch targets, explicit calls in new Python files.')
print('Excluded: interpreter and dependency internals, post-cut activity. '+doc['tail'])
print('PASS 43 files, 5 receipt pairs, 2 skills, 29 shell calls, 6 patches, 3 syntax trees.')
