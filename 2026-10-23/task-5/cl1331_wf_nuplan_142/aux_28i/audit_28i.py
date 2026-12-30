"""Only the declared administrative sources, this turn's commands and new local code."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parent
root = base.parents[1]
info = json.loads((base / 'records/commands_28i.json').read_text(encoding='utf-8'))
print(info['source'])


def check(k, got, want):
    print(k, "observed=", got, "expected=", want, flush=True)
    if got != want:
        raise ValueError(k)


digests = {}
for doc in info['docs']:
    k = int(doc['id'][1:])
    raw = (root / doc['path'][3:]).read_bytes()
    digests[k] = sha256(raw).hexdigest()
    check(doc['id'] + ' ' + doc['type'] + ' ' + doc['path'], digests[k], doc['sha'])
    if k in (202,204,209,211):
        text = raw.decode('utf-8-sig').splitlines()
        check('binding', text[1], 'draft sha256 after fill: ' + digests[k-1])
        check('last', text[-1], 'RESULT: PASS')
    if k == 205:
        line = raw.decode('utf-8-sig').splitlines()[28]
        for row, model, topic in [
            ('N04','Wayformer','开发 · 07 正幅与三颗零幅凭据'),
            ('N05','Wayformer','开发 · N1 / N1b 四幅及固定 U32'),
            ('N06','Wayformer','开发 · N2 重测与方案 C'),
            ('N12','Wayformer','开发 · B4 同首选上界、差带'),
            ('A04','跨模型','历史动态范围 · 对象数 × 车速')]:
            start = '["' + row + '","' + model + '","' + topic + '",'
            check(row+' r11 L29', line.count(start), 1)
            check(row+' board-state', ',"待核证",' in line.split(start,1)[1].split('],',1)[0], True)
    if k == 219:
        for j, item in enumerate((218,217,216)):
            check('before', raw.decode('utf-8').splitlines()[j].split()[0], digests[item])
    if k == 221:
        check('actual-exit', raw.decode('utf-8').splitlines()[-1], 'exit=0')
for skill, expected in info['skills']:
    p = Path.home() / '.codex/skills' / skill / 'SKILL.md'
    check('工具 §0 '+str(p), sha256(p.read_bytes()).hexdigest(), expected)

heads = re.compile(r'(?i)(?:^|[;\n|&{])\s*(?:sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|'
                   r'rename-item|clear-content|set-content|copy-item|kill|stop-process|ssh|scp|sftp|'
                   r'curl|invoke-webrequest|invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
for n, row in enumerate(info['commands'],1):
    full = info['preambles'][row['preamble']] + row['cmd']
    check('PowerShell '+str(n), (row['exit'], heads.findall(full)), (0, []))
    if 'Out-File' in full:
        check('exclusive', '-NoClobber' in full, True)
for edit in info['edits']:
    check('patch '+edit, edit.startswith('cl1331_wf_nuplan_142/aux_28i/'), True)
bad = set('remove unlink rmdir rmtree move rename system kill Popen run socket connect write_bytes write_text send exec eval'.split())
for name in ('nw_receipts.py','verify_28i.py'):
    source = ast.parse((base/name).read_text(encoding='utf-8'))
    calls = {getattr(n.func,'id',getattr(n.func,'attr','')) for n in ast.walk(source)
             if isinstance(n,ast.Call)}
    check('AST '+name,sorted(calls & bad),[])
print('END', len(info['commands']), 'commands', len(info['edits']), 'edits', len(digests), 'files plus skills')
