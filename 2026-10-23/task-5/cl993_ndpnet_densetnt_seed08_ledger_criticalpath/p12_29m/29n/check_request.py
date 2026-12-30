"""This verifier does not execute the request or import its target."""
import ast
import json
from pathlib import Path
from hashlib import sha256
import re
D=Path(__file__).resolve().parent
T=D.parents[2]
source=json.loads((D/'premises.json').read_bytes())
def check(k,obs,want):
    print(k,'observed=',obs,'expected=',want,flush=True)
    if obs!=want:
        raise ValueError(k)
def old(k):
    p,h=source[k]
    b=(T/p).read_bytes()
    check(k+' matches source',sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig')
def lines(k,a,b):
    return old(k).splitlines()[a-1:b]
def constants(tree):
    return {n.targets[0].id: n.value for n in tree.body if isinstance(n,ast.Assign)
            and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
def calls(fn):
    return [(n.lineno,ast.unparse(n.func)) for n in ast.walk(fn) if isinstance(n,ast.Call)]
def policy(text):
    check('request hash matches approved draft',sha256(text).hexdigest()=='20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6',True)
    script=text.decode('ascii')
    check('shell',script.splitlines()[:4],['nvidia-smi --help >/dev/null || exit 71','set -eu','ulimit -c 0',
          "exec /usr/bin/python3 -IB - <<'DENSE_29N_ADMIN_ONLY'"])
    check('end',script.splitlines().count('DENSE_29N_ADMIN_ONLY'),1)
    check('only heredoc',script.splitlines()[-1],'DENSE_29N_ADMIN_ONLY')
    module=(D/'anchor_n.py').read_bytes()
    body='\n'.join(script.splitlines()[4:-1])+'\n'
    check('same origin code',body.startswith(module.decode('ascii')+'\n'),True)
    src=ast.parse(body)
    defs={n.name:n for n in src.body if isinstance(n,ast.FunctionDef)}
    A=constants(src)
    check('copied literals', ('\n'.join(lines('M25',43,49)+lines('M25',51,58)+lines('M22',16,17)+lines('M23',9,14))+'\n') in body,True)
    check('B close tied to activation',ast.literal_eval(A['CLOSE_IDENT'])==
          ast.literal_eval(constants(ast.parse(old('activation24.py')))['CLOSE']),True)
    check('R9 and primitives', all(ast.literal_eval(A[k])==source[n][1] for k,n in
          [('R9_SHA','M17'),('PRIM_SHA','M18'),('DEEP_SHA','M24')]),True)
    check('three checkpoints',tuple(ast.literal_eval(A['WEIGHTS']).values())==
          ast.literal_eval(constants(ast.parse(old('M22')))['WEIGHTS'].args[0].args[1]),True)
    version=ast.literal_eval(A['T1_SOFTWARE'])
    check('code pins',len(version),10)
    tree=json.loads(old('M14'))
    check('tree',all(sha==tree.get(f,source['leg24.py'][1] if f=='leg24.py' else
        source['M15'][1] if f=='worker24.py' else None) for f,sha in version.items()),True)
    check('one admin read site',[(func,call) for func,node in defs.items() for _,call in calls(node)
        if call in ('os.open','open','Path.open','os.listdir','os.scandir','os.system','os.execv','exec','eval')],
        [('admin_bytes','os.open')])
    check('admin restriction','p=ADMIN[role]' in ast.get_source_segment(body,defs['admin_bytes']),True)
    check('read flags','os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK' in body,True)
    check('only fixed metadata for products', sorted(ast.unparse(n) for n in ast.walk(defs['status']) if isinstance(n,ast.Call)
            and ast.unparse(n.func)=='admin_bytes')==sorted(["admin_bytes('close')","admin_bytes('code.' + key)"]),True)
    check('no output detail',[ast.unparse(n.args[0]) for n in ast.walk(src) if isinstance(n,ast.Call)
            and ast.unparse(n.func)=='print' and isinstance(n.args[0],ast.Constant)],["'P12-DenseTNT-29N ADMIN_HOLD'"])
    for key,pattern in filters.items():
        check(key+' rule clear',re.search(pattern,script) is None,True)
w=(T/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
check('wrapper',sha256(w).hexdigest()=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',True)
W=constants(ast.parse(w))
filters={k:ast.literal_eval(W[k].args[0]) for k in ('DENY','RM')}
b=(D/'REQUEST_DENSE_29N_01.sh').read_bytes()
policy(b)
for label,s in [('base',b),('single-edit',b[:10]+b'!'+b[11:])]:
    check(label+' pin',sha256(s).hexdigest()=='20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6',label=='base')
print('29N READ ONLY REQUEST STATIC PASS')
