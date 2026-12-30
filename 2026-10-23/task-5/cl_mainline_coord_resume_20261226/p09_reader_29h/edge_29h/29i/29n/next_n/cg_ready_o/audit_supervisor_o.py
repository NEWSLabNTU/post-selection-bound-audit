"""Current PC incremental audit. No reading any private child object."""
import ast
from hashlib import sha256
from pathlib import Path
import re

here = Path(__file__).resolve().parent
out = here/'records'
lines = (out/'commands.txt').read_text('utf8').splitlines()
raw = {}
with (out/'scan.txt').open('x', encoding='utf8') as f:
    def check(title, found, expected):
        print(title,'observed',found,'expected',expected,file=f,flush=True)
        if found != expected:
            raise AssertionError(title)
    for line in lines[:30]:
        n, role, path = line.split(' ',2)
        data = (here.parents[6]/path).read_bytes()
        raw[int(n)] = data
        print(n,role,sha256(data).hexdigest(),path,file=f)
    for a,b in ((1,2),(3,4),(8,9),(18,19)):
        r = raw[b].decode('utf-8-sig').splitlines()
        check(str(b)+' fill',r[1].split()[-1],sha256(raw[a]).hexdigest())
        check(str(b)+' result',r[-1],'RESULT: PASS')
    check('pin count',len(raw[27].splitlines()),26)
    check('unchanged',raw[27]==raw[30],True)
    check('stderr bytes',len(raw[29]),0)
    check('first',raw[28].splitlines()[-1],b'RESULT: PASS')
    print('observations',raw[28].count(b' observed '),file=f)
    check('model field names in streams',re.findall(
        rb'(?i)winner|threshold|beta|output_sha256|calibration|binding_sha256|[0-9a-f]{64}',raw[28]+raw[29]),[])
    danger = r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[s for s in lines if s.startswith('>') and re.search(danger,s)],[])
    for i in (24,25):
        calls = sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                       if isinstance(n,ast.Call))
        print(i,calls,file=f)
        blocked = {'unlink','rename','rmdir','remove','rmtree','system','eval','connect',
                   'Popen','kill','terminate','chmod'}
        check('direct calls',[(line,name) for line,name in calls if name.split('.')[-1] in blocked],[])
    # Synthetic administrative marker names only. No private artifact listing.
    for p in sorted(out.glob('*_admin')):
        print('fixture-2',p.name,sorted(x.name for x in p.iterdir()),file=f)
    with (out/'addition.diff').open('xb') as patch:
        source=raw[24].splitlines(keepends=True)
        patch.write(b'--- /dev/null\n+++ b/cg_supervisor_o.py\n@@ -0,0 +1,%d @@\n'%len(source))
        patch.writelines(b'+'+row for row in source)
    print('RESULT: PASS',file=f)
