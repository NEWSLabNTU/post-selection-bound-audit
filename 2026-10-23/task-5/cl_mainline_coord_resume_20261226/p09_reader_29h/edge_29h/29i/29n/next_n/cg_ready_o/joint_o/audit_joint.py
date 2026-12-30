"""Direct commands and AST audit. Synthetic admin marker names only."""
from pathlib import Path
from hashlib import sha256
import ast
import re

here=Path(__file__).resolve().parent
out=here/'records'
lines=(out/'commands.txt').read_text('utf8').splitlines()
raw={}
with (out/'scan.txt').open('x',encoding='utf8') as f:
    def check(title,seen,expected):
        print(title,'observed',seen,'expected',expected,file=f,flush=True)
        if seen!=expected:
            raise AssertionError(title)
    for line in lines[:37]:
        n,role,path=line.split(' ',2)
        data=(here.parents[7]/path).read_bytes()
        raw[int(n)]=data
        print(n,role,sha256(data).hexdigest(),path,file=f)
    for a,b in ((1,2),(11,12)):
        r=raw[b].decode('utf-8-sig').splitlines()
        check(str(b)+' fill',r[1].split()[-1],sha256(raw[a]).hexdigest())
        check(str(b)+' result',r[-1],'RESULT: PASS')
    check('pins',len(raw[34].splitlines()),33)
    check('unchanged',raw[34]==raw[37],True)
    check('stderr',len(raw[36]),0)
    check('test',raw[35].splitlines()[-1],b'RESULT: PASS')
    print('observations',raw[35].count(b' observed '),file=f)
    check('private fields in output',re.findall(
        rb'(?i)winner|threshold|beta|output_sha256|binding_sha256|[0-9a-f]{64}',raw[35]+raw[36]),[])
    danger=r'(?i)\b(remove-item|move-item|rm|del|ssh|scp|curl|start-process|stop-process|git|rmdir)\b'
    check('commands',[s for s in lines if s.startswith('>') and re.search(danger,s)],[])
    for i in (30,31,32):
        calls=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(ast.parse(raw[i]))
                     if isinstance(n,ast.Call))
        print(i,calls,file=f)
        blocked={'unlink','rename','rmdir','remove','rmtree','system','eval','connect',
                 'Popen','kill','terminate','chmod','run_member','fit_one'}
        check('direct calls',[(line,name) for line,name in calls if name.split('.')[-1] in blocked],[])
        if i==30:
            check('delegated original run',sum(name=='launch.run_one' for _,name in calls),1)
    for p in sorted(out.glob('*/admin')):
        print('fixture-2',p.parent.name,sorted(x.name for x in p.iterdir()),file=f)
    with (out/'addition.diff').open('xb') as patch:
        src=raw[30].splitlines(keepends=True)
        patch.write(b'--- /dev/null\n+++ b/joint_o.py\n@@ -0,0 +1,%d @@\n'%len(src))
        patch.writelines(b'+'+s for s in src)
    print('RESULT: PASS',file=f)
