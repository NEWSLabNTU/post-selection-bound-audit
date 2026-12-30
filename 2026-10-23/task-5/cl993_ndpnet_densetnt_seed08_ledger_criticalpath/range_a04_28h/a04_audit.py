"""Scan this Codex branch's visible operations and materialize its annotated list."""
import re
import ast
from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
branch = Path(__file__).name.split('_')[0]
raw = (root / 'records' / (branch+'_visible.txt')).read_text('utf8')
commands, inventory = raw.split('\n--FILES--\n')
pat = re.compile(r'(?i)(?:^|[;&|{}\s])(?:rm|mv|del|move|rd|rmdir|remove-item|move-item|clear-content|set-content|out-file|copy-item|ssh|scp|rsync|sftp|curl|wget|invoke-webrequest|invoke-restmethod)(?=\s|$)|(?:\.(?:Delete|Move|Unlink|Replace)\()|(?<!\d)>[> ]')
bad=[]
for i, line in enumerate(commands.splitlines(),1):
    hits=pat.findall(line)
    if hits:bad.append(('command',i,hits))
print('visible-lines',len(commands.splitlines()))
print('scope Codex per-order direct tool commands, shared helpers once, initial plain reads normalized, inserted source scanned separately. Not a complete session-export or nested-tool trace.')
print('role/supporting paragraph, file, operation')
for row in inventory.splitlines():
    role,name,operation=row.split('\t')
    print(row)
    if role=='工具':continue
    item=(root if operation.startswith('create') else root.parents[1])/name
    if not item.is_file():
        bad.append(('missing',name))
    if name.endswith('.py'):
        src=ast.parse(item.read_bytes())
        for node in ast.walk(src):
            if isinstance(node,ast.Call):
                verb=getattr(node.func,'attr',getattr(node.func,'id',''))
                if verb in ('unlink','remove','rmdir','rmtree','rename','replace','move',
                            'write_text','write_bytes','system','Popen','exec','eval','connect'):
                    bad.append(('call',name,node.lineno,verb))
print('manual tail helper: CreateNew for audit, report and gate.post; local gate_all creates adjacent receipt. Read back digests and last line. No server operations. No asserted missing files.')
print('findings observed=',bad,'expected=[]')
if bad:raise SystemExit(1)
