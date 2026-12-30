"""Codex scoped transcript scan for this local candidate only."""
import ast
import json
import re
from hashlib import sha256
from pathlib import Path

here = Path(__file__).resolve().parent
commands = json.loads((here / 'records/commands01.json').read_text(encoding='utf-8'))
op = re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|del|erase|mv|move|ren|rename|unlink|shred|'
                r'remove-item|move-item|clear-content|set-content|rename-item|stop-process|'
                r'stop-job|taskkill|kill|pkill|truncate|sudo|ssh|scp|rsync|git\s+(?:reset|clean|push))(?=\s|$)')
found = []
print('scope Codex messages from the local band assignment through check_band_k.py and checksums')
print('source records/commands01.json. Calls 1-6 and add-file entries transcribed, execution calls from tool record')
print('excluded audit-file assembly, scan itself, handoff message and prior separate assignments')
for n, (role, command) in enumerate(commands, 1):
    print('CALL', n, role, command)
    found.extend((n, word) for word in op.findall(command))
    if '>' in command or 'Tee-Object' in command:
        print('REVIEW new pre01 or check01 stream', n)
for name in ('check_band_k.py', 'band_k.py'):
    source = (here / name).read_bytes()
    print('SOURCE', name, sha256(source).hexdigest())
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call):
            func = node.func
            token = getattr(func, 'attr', getattr(func, 'id', ''))
            if token in ('remove', 'rmdir', 'unlink', 'rmtree', 'rename', 'replace', 'write_bytes',
                         'write_text', 'system', 'popen', 'Popen', 'kill', 'truncate', 'open'):
                found.append((name, node.lineno, token))
            if token in ('exec', 'read_bytes'):
                print('REVIEW pinned software or local candidate', name, node.lineno, token)
print('COUNT', len(commands), 'expected', 10)
print('DESTRUCTIVE_OR_EXTERNAL', found, 'expected []')
if len(commands) != 10 or found:
    raise SystemExit(1)
print('RESULT: PASS')
