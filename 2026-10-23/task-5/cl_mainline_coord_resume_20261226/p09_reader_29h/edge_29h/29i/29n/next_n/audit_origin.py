"""Static Codex command and source audit restricted to the incremental item."""
from pathlib import Path
from hashlib import sha256
import ast
import re

here = Path(__file__).resolve().parent
root, out = here.parents[5], here/'records'
lines = (out/'commands.txt').read_text('utf8').splitlines()
raw = {}
with (out/'scan.txt').open('x', encoding='utf8') as f:
    def check(title, found, expected):
        print(title,'observed',found,'expected',expected,file=f,flush=True)
        if found != expected:
            raise AssertionError(title)
    for line in lines[:49]:
        n, role, path = line.split(' ',2)
        data = (root/path).read_bytes()
        raw[int(n)] = data
        print(n,role,sha256(data).hexdigest(),path,file=f)
    for a,b in ((1,2),(13,14)):
        r = raw[b].decode('utf-8-sig').splitlines()
        check(str(b)+' fill',r[1].split()[-1],sha256(raw[a]).hexdigest())
        check(str(b)+' result',r[-1],'RESULT: PASS')
    check('pin count',len(raw[46].splitlines()),45)
    check('unchanged',raw[46]==raw[49],True)
    check('stderr bytes',len(raw[48]),0)
    check('first',raw[47].splitlines()[-1],b'RESULT: PASS')
    print('observations',raw[47].count(b' observed '),file=f)
    danger = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[s for s in lines if s.startswith('>') and re.search(danger,s)],[])
    for i in (43,44):
        calls = sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                       if isinstance(n,ast.Call))
        print(i,calls,file=f)
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect',
                   'Popen','kill','attach','write_text','write_bytes'}
        check('direct calls',[(line,name) for line,name in calls if name.split('.')[-1] in blocked],[])
    with (out/'addition.diff').open('xb') as patch:
        source=raw[43].splitlines(keepends=True)
        patch.write(b'--- /dev/null\n+++ b/origin_n.py\n@@ -0,0 +1,%d @@\n'%len(source))
        patch.writelines(b'+'+row for row in source)
    print('RESULT: PASS',file=f)
