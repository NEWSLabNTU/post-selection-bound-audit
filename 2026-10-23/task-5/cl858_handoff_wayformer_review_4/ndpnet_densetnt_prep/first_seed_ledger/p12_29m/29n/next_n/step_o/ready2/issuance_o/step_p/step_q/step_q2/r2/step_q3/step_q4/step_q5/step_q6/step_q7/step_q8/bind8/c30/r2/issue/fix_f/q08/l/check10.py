from pathlib import Path
import json,io,hashlib,re,textwrap,ast
D=Path(__file__).resolve().parent
def exact(path,sha):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha
    return raw.decode()
old=exact(D.parent/'q09/o9k.sh','7336f62073c6ed6a639244cb01cdf2f1b035271f95b049f4c140f8314558c13e').replace('29Q09','29Q10')
src=exact(D/'o10.sh','08dfe399ef950ada2c92b4a18eb9b24b4cfcc09d79a3a061e0dd7df4b1eece5f')
ps=exact(D/'r10.ps1','64c450d86304f5db4db0f100d2ca146e701bc91f0049e5660a90a9609d1823b3')
service=exact(D/'c/side/service_q3.py','f977bc47f7a378cbcb7c84bc60ad502a71e245fd78fad95f3166e6c418971534')
def pick(x):
    return [r for r in x.splitlines() if any(k in r for k in ('os.','probe(','Path(','markers(','readline','journal=','header=','digest(','16384','8388608','header['))]
assert pick(old)==pick(src) and src.count('__BOUND_CHANNEL_SHA__')==1
assert src.count('os.open(')==1 and src.count('print(')==2
print('read sites and binding unchanged, one journal open, two identity passes')
f=next(n for n in ast.walk(ast.parse(service)) if isinstance(n,ast.FunctionDef) and n.name=='list_origin')
kinds={n.value.value for n in ast.walk(f) if isinstance(n,ast.Return)}
assert len(kinds)==10 and all(repr(k) in ps for k in kinds)
for n,token in [(36,'account-hold'),(252,"return 'imports'"),(309,"'parent'"),(325,"'child'"),(491,"'list-origin'"),(492,'309')]:
    assert token in service.splitlines()[n-1]
assert 'ND10_ADMIN | P12_ND_29Q10 | P12_ND_29Q_AUDIT10 | 2 | 241 | 60' in ps
def need(x):
    if not x:raise ValueError()
def digest(x):return hashlib.sha256(x).hexdigest().encode()
def parse(program,*events):
    # Exercise only the original decoder in memory. No path calls or probe code.
    assert 'exec ' not in program[program.index('    facts='):]
    pre=program[program.index('    facts='):program.index("    if info['journal']:")]
    loop=program[program.index('            while True:'):program.index('    need(info==markers())')]
    prev=digest(b'')
    stream=io.BytesIO()
    for seq,ev in enumerate([('scope',),*events],1):
        raw=(json.dumps([seq,prev.decode(),1,*ev],separators=(',',':'))+'\n').encode()
        stream.write(raw)
        prev=digest(raw)
    stream.seek(0)
    ns=dict(f=stream,json=json,need=need,re=re,seq=0,prev=digest(b''),digest=digest)
    exec(textwrap.dedent(pre)+textwrap.dedent(loop),ns)
    return [ns[k] for k in ('phase','first','facts')],ns.get('location')
for role,ln in [('parent',309),('child',325)]:
    denied=('decision',role,'imports',False,1)
    for kind in kinds:
        row=('list-origin',role,kind,36,252,ln)
        events=(denied,row,('stopped','after',None,None,['deny']))
        result,loc=parse(src,*events)
        assert result==parse(old,*events)[0] and result[1]=='deny_imports'
        assert loc==f'{role}:{kind}:36:252:{ln}'
    assert parse(src,denied)[1]=='none'
    assert parse(src,('hold',),denied,row)[1]=='none'
    for bad in [(row,),(denied,row,row),(denied,(*row[:-1],0)),(denied,('list-origin',role,'unknown',36,252,ln)),(denied,('list-origin',role,kind,36.0,252,ln)),(denied,('exit',),row)]:
        try:parse(src,*bad)
        except ValueError:pass
        else:raise AssertionError
print('20 located, 4 absent or later, 12 malformed refusals, legacy projection matches')
print('RESULT: PASS')
