"""Codex direct command and source inventory, current PC item only."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re

here = Path(__file__).resolve().parent
root, out = here.parents[6], here/'records'
lines = (out/'commands.txt').read_text('utf8').splitlines()
raw = {}
with (out/'scan.txt').open('x', encoding='utf8') as f:
    def check(title, found, expected):
        print(title,'observed',found,'expected',expected,file=f,flush=True)
        if found != expected:
            raise AssertionError(title)
    for line in lines[:42]:
        n, role, path = line.split(' ',2)
        data = (root/path).read_bytes()
        raw[int(n)] = data
        print(n,role,sha256(data).hexdigest(),path,file=f)
    for a,b in ((1,2),(13,14),(16,17),(19,20)):
        r = raw[b].decode('utf-8-sig').splitlines()
        check(str(b)+' fill',r[1].split()[-1],sha256(raw[a]).hexdigest())
        check(str(b)+' result',r[-1],'RESULT: PASS')
    check('pin count',len(raw[39].splitlines()),38)
    check('unchanged',raw[39]==raw[42],True)
    check('stderr bytes',len(raw[41]),0)
    check('first',raw[40].splitlines()[-1],b'RESULT: PASS')
    print('observations',raw[40].count(b' observed '),file=f)
    danger = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[s for s in lines if s.startswith('>') and re.search(danger,s)],[])
    for i in (36,37):
        calls = sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                       if isinstance(n,ast.Call))
        print(i,calls,file=f)
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect_ex',
                   'Popen','kill','attach','write_text','write_bytes'}
        check('direct calls',[(line,name) for line,name in calls if name.split('.')[-1] in blocked],[])
    for name in ('current','engineering','mutex','owner','private','objects'):
        for p in sorted((out/name).iterdir()):
            print('fixture-2',p.relative_to(out),sha256(p.read_bytes()).hexdigest(),file=f)
    original = json.loads((out/'current/initial-copy').read_bytes())
    current = json.loads((out/'current/state').read_bytes())
    check('initial revoked',original['snapshot']['revoked'] is False,True)
    original['snapshot']['revoked'] = True
    check('only withdrawal changed',current == original,True)
    with (out/'addition.diff').open('xb') as patch:
        source=raw[36].splitlines(keepends=True)
        patch.write(b'--- /dev/null\n+++ b/control_adapter.py\n@@ -0,0 +1,%d @@\n'%len(source))
        patch.writelines(b'+'+row for row in source)
    print('RESULT: PASS',file=f)
