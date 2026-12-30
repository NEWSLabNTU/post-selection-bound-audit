"""Codex local review of this item's normalized direct command transcript."""
import ast
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
root, output = here.parents[5], here/'records'
lines = (output/'commands.txt').read_text('utf8').splitlines()
raw = {}
with (output/'scan.txt').open('x', encoding='utf8') as out:
    def check(key, seen, expected):
        print(key,'observed',seen,'expected',expected,file=out,flush=True)
        if seen != expected:
            raise AssertionError(key)

    for line in lines[:48]:
        n, role, name = line.split(' ',2)
        data = (root/name).read_bytes()
        raw[int(n)] = data
        print(n,role,sha256(data).hexdigest(),name,file=out)
    check('before/after',raw[45]==raw[48],True)
    check('pin count',len(raw[45].splitlines()),24)
    check('first',raw[46].splitlines()[-1],b'RESULT: PASS')
    check('stderr bytes',len(raw[47]),0)
    print('observations',raw[46].count(b' observed '),file=out)
    for a,b in ((1,2),(8,9),(11,12)):
        items=raw[b].decode('utf-8-sig').splitlines()
        check(str(b)+' fill',items[1].split()[-1],sha256(raw[a]).hexdigest())
        check(str(b)+' result',items[-1],'RESULT: PASS')
    danger = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('direct commands',[s for s in lines if s.startswith('>') and re.search(danger,s)],[])
    for i in (41,42,43):
        calls = sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                       if isinstance(n,ast.Call))
        print(i, calls, file=out)
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','exec','connect','Popen','kill'}
        check('direct calls',[(line,f) for line,f in calls if f.split('.')[-1] in blocked],[])
    for name in ('fiction.bin','locks/delta/lock'):
        f = output/name
        print('fixture-2',name,f.stat().st_size,sha256(f.read_bytes()).hexdigest(),file=out)
    with (output/'addition.diff').open('xb') as patch:
        for i in (41,42):
            source=raw[i].splitlines(keepends=True)
            name=lines[i-1].split('/')[-1].encode('ascii')
            patch.write(b'--- /dev/null\n+++ b/'+name+b'\n@@ -0,0 +1,%d @@\n'%len(source))
            patch.writelines(b'+'+row for row in source)
    print('RESULT: PASS',file=out)
