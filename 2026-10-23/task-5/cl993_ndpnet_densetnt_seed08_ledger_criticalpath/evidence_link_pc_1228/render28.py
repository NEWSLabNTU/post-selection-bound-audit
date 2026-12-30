"""Offline builder. Credentials and reference bytes are never returned by the station."""
import ast
import hashlib
import json
import re

def one(seq):
    (v,)=seq
    return v

def signed(source, name):
    return one(n.value for n in ast.parse(source).body if isinstance(n,ast.Assign)
               and len(n.targets)==1 and getattr(n.targets[0],'id',None)==name)

def render(probe,origin,wrapper,reference):
    if b'\r' in probe or not probe.isascii():
        raise ValueError('line endings')
    root=ast.literal_eval(signed(origin,'J').args[0])
    tree=ast.parse(origin)
    def test(field):
        return one(n for n in ast.walk(tree) if isinstance(n,ast.Compare)
                   and isinstance(n.left,ast.Call) and getattr(n.left.func,'attr',None)==field)
    host=ast.literal_eval(test('gethostname').comparators[0])
    uid=ast.literal_eval(test('getuid').comparators[-1])
    who=one(n for n in ast.walk(tree) if isinstance(n,ast.Compare) and getattr(n.left,'attr',None)=='pw_name')
    user=ast.literal_eval(who.comparators[0])
    if not (type(uid) is int and root.startswith('/') and
            all(type(x) is str and x.isascii() and not any(c in x for c in '\n\r') for x in (host,user,root))):
        raise ValueError('authority')
    if reference['attempt']!='DenseTNT-CL1330-T1-a01' or reference['stage']!='B3-intake':
        raise ValueError('attempt')
    expected={}
    if sorted(reference['seeds'])!=['20261006','20261007','20261008']:
        raise ValueError('seeds')
    for k,e in sorted(reference['seeds'].items()):
        v=[reference['plan'],e['ack'],e['intake']]
        if not all(re.fullmatch('[a-f0-9]{64}',x) and int(x,16) for x in v):
            raise ValueError('pins')
        expected[k]=hashlib.sha256(('|'.join([reference['attempt'],'WOMD','ACK28',k]+v)).encode('ascii')).hexdigest()
    if len(set(expected.values()))!=3:
        raise ValueError('distinct')
    tail='\nraise SystemExit(run(*'+repr((host,user,uid,root,expected))+'))\n'
    body=probe.decode('ascii')+tail
    compile(body,'<ADMIN>','exec')
    text=("nvidia-smi --help >/dev/null || exit 68\nset -eu\numask 077\nulimit -c 0\n"
          "export CUDA_VISIBLE_DEVICES=''\nexec /usr/bin/python3 -IB - <<'PY'\n"+body+"PY\n")
    for policy in ['DENY','RM']:
        expr=ast.literal_eval(signed(wrapper,policy).args[0])
        if re.search(expr,text):
            raise ValueError('guard')
    return text.encode('ascii')
