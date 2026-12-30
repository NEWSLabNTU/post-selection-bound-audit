"""Audit this paper-only turn from its exact Codex tool calls. No source traversal."""
from pathlib import Path
from hashlib import sha256
import json
import re

work = Path(__file__).resolve().parent
root = work.parents[1]
snap = work / 'records/commands_28k.json'
note = json.loads(snap.read_text(encoding='utf-8-sig'))
print(note['source'], flush=True)
print('audit', sha256(Path(__file__).read_bytes()).hexdigest(), 'commands', sha256(snap.read_bytes()).hexdigest())


def compare(name, observed, expected):
    print(name, 'observed=', observed, 'expected=', expected, flush=True)
    if observed != expected:
        raise ValueError(name)


compare('document list', [item['id'] for item in note['docs']], ['C'+str(i) for i in range(401,428)])
lines, pins = {}, {}
for item in note['docs']:
    key, rel = item['id'], item['path']
    raw = (root / rel[3:]).read_bytes()
    pins[key] = sha256(raw).hexdigest()
    compare(key+' '+item['role']+' '+rel, pins[key], item['sha'])
    if key in ('C402','C404','C406','C407','C408','C409','C413','C414','C416',
               'C417','C418','C421','C422','C424'):
        lines[key] = raw.decode('utf-8-sig').splitlines()
for n in (402,404,414,416):
    key = 'C'+str(n)
    compare(key+' fill', lines[key][1], 'draft sha256 after fill: '+pins['C'+str(n-1)])
    compare(key+' end', lines[key][-1], 'RESULT: PASS')
for name in ('research-core','research-analysis'):
    path = Path.home()/'.codex/skills'/name/'SKILL.md'
    compare('工具 '+name, sha256(path.read_bytes()).hexdigest(),dict(a.split() for a in lines['C406'][:2])[name])
compare('line anchors', len(note['citations']), 22)
for c in note['citations']:
    actual = lines[c['source']][c['line']-1]
    compare(c['id']+' '+c['source']+' L'+str(c['line']), c['needle'] if c['needle'] in actual else 'not found', c['needle'])
compare('C422 L17-19 item five', any('只准查已有汇总' in a for a in lines['C422'][16:19]), True)
review = json.loads('\n'.join(lines['C417']))
for key in ('request_authority','operational_order','objects'):
    compare('C417 '+key,review[key],None)
compare('C417 limited fields',sorted(review['allowlist']),['B4_PAIRED_DIFFERENCE','B4_SAME_FIRST'])
bad = re.compile(r'(?i)(?:^|[;\n|&{])\s*(?:sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|rename-item|'
                 r'clear-content|set-content|copy-item|out-file|kill|stop-process|ssh|scp|sftp|curl|'
                 r'invoke-webrequest|invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
compare('commands',len(note['commands']),20)
for c in note['commands']:
    text = note['preambles'][c['env']] + c['cmd']
    compare('command '+str(c['n'])+' exit, destructive/remote/output heads',
            [c['rc'],[m.group().strip() for m in bad.finditer(text)]],[0,[]])
compare('patch only',note['edits'],[(work/'records/step0_28k.txt').relative_to(root).as_posix()])
print('Scan covers recorded shell command heads and patch targets, excludes tool internals.')
print(note['tail'])
print('PASS 27 pins, 4 receipt pairs, 2 skills, 22 cited lines, original scope and empty fields, 20 shell calls, 1 patch.')
