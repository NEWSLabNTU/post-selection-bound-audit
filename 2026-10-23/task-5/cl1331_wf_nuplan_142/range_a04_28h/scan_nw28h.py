"""Codex 28H command and file list, restricted to this turn, no history discovery."""
import ast
import hashlib
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parent
root = base.parents[1]
log = json.loads((base / 'records/inputs_nw28h.json').read_text(encoding='utf-8'))
print(log['source'])
print(log['prior'])
print(log['preflight'])


def compare(tag, seen, expected):
    print(tag, 'observed=', seen, 'expected=', expected, flush=True)
    if seen != expected:
        raise AssertionError(tag)


docs = {}
for row in log['files']:
    key = int(row['k'][1:])
    path = root / row['p'][3:]
    raw = path.read_bytes()
    compare(f"{row['k']} {row['role']} {row['p']}", hashlib.sha256(raw).hexdigest(), row['sha'])
    if key in (102,105,107,109,111,113,115):
        lines = raw.decode('utf-8-sig').splitlines()
        compare(row['k'] + ' after-fill', lines[1], 'draft sha256 after fill: ' + docs[key-1])
        compare(row['k'] + ' last', lines[-1], 'RESULT: PASS')
    docs[key] = row['sha']
for item in log['skills']:
    p = Path.home() / '.codex/skills' / item['name'] / 'SKILL.md'
    compare('工具 §0 ' + str(p), hashlib.sha256(p.read_bytes()).hexdigest(), item['sha'])
print('工具 §3 失误探位仅见命令13，不在文件清单，未打开该猜测位置。')
print('工具 §3 输入 records/inputs_nw28h.json 和 scan_nw28h.py。新底单、文证和门程序另作手工补记。')

shell = re.compile(r'(?i)(?:^|[;\n|&{])\s*(?:sudo|rm|rmdir|del|remove-item|move-item|mv|erase|rd|'
                   r'rename-item|clear-content|set-content|copy-item|kill|stop-process|ssh|scp|sftp|'
                   r'curl|invoke-webrequest|invoke-expression|git\s+(?:reset|clean|push|restore))(?=\s|;|$)')
for e in log['preambles']:
    compare('variable block from ' + str(e['first']), shell.findall(e['body']), [])
for i, s in enumerate(log['cmds'], 1):
    compare('shell ' + str(i), shell.findall(s), [])
    if 'Out-File' in s:
        compare('exclusive ' + str(i), '-NoClobber' in s, True)
for f in log['edits']:
    compare('patch ' + f, f.startswith('cl1331_wf_nuplan_142/range_a04_28h/'), True)
compare('PS helper', shell.findall((base / 'location_e1.ps1').read_text(encoding='utf-8')), [])
banned = {'remove','unlink','rmdir','rmtree','move','rename','system','kill','Popen','run','socket','connect',
          'write_bytes','write_text','send','exec','eval'}
for name in ('location_raw.py','check_nw28h.py','nw28h.py'):
    tree = ast.parse((base / name).read_text(encoding='utf-8'))
    names = [getattr(n.func, 'id', getattr(n.func, 'attr', '')) for n in ast.walk(tree)
             if isinstance(n, ast.Call)]
    # dataclasses.replace constructs an immutable value and is not a filesystem rename.
    compare('AST ' + name, sorted(banned.intersection(names)), [])
print('END',len(log['cmds']),'commands',len(log['edits']),'edits',len(docs),'bound sources plus two skills')
