"""Administrative fixture only. No production envelope, ticket, request or audit."""
from pathlib import Path
from hashlib import sha256
from types import ModuleType
import json,sys
if not (__debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode):
    raise ValueError('flags')
D=Path(__file__).resolve().parent
def src(path,h):
    b=path.read_bytes()
    assert path.resolve(strict=True)==path and sha256(b).hexdigest()==h,path.name
    return b
def unique(pairs):
    assert len(dict(pairs))==len(pairs)
    return dict(pairs)
def exact(a,b):
    assert type(a)==type(b)
    if type(a) is dict:
        assert set(a)==set(b)
        for k in a:exact(a[k],b[k])
    elif type(a) is list:
        assert len(a)==len(b)
        for u,v in zip(a,b,strict=True):exact(u,v)
    else:assert a==b
def reject(f,reason):
    try:f()
    except ValueError as exc:assert exc.args==(reason,),exc.args
    else:raise AssertionError(reason)
    print('rejected',reason)
src(Path(__file__),sys.argv[1])
src(D/'dt_q8_plan.txt','3b7e81d67898bc1a9b0ffbc1fc9c69e713d0043842c904f2a125389038ef3fb4')
book='24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f'
prior='8619f7897a7c689d65cafbf06b0ea9f378b0ef076f89820217a95e4837745467'
p='8d3c79241d334358b87d994eb7d3d3f03c8d8003cdad45cd10b168a1f1a3d139'
b='062ab6f6b91791099605eaf5d7d51416f565203a0ff98714f6f07cdd9ef467ce'
t='bf33820a3a8e6c56cd1ce00259ce53e2bf21f92c6bb81646ea93634049672d89'
q8=src(D/'dt_book_29q8.py','f0322169d09e19d1cd4c4432b06192707d0a89eb8684eef501fa6b39049d61f9')
q5=src(D/'dt_book_29q5.py',book)
first=q8.index(b"    checked(D/'dt_book_29q5.py'")
last=q8.index(b"        path,digest=index['files'][name]")
assert (q8[:first]+b'    def part(name):\n'+q8[last:]).replace(b'binding_q8.py',b'binding_q.py').replace(
    b'dt_terms_q8.py',b'dt_terms_q.py').replace(b'dt_binding_q8',b'dt_binding_q5').replace(
    b'dt_terms_q8',b'dt_terms_q5')==q5
m=ModuleType('dt_projection')
m.__file__=str(D/'dt_book_29q8.py')
exec(compile(q8,m.__file__,'exec'),m.__dict__)
P=m.Q/'work/landing_o/step_p'
B=P/'step_q'
port=src(P/'port_q8.py',p)
bind=src(B/'binding_q8.py',b)
terms=src(B/'dt_terms_q8.py',t)
assert port.replace(b'ACCESS_Q5_r3.',b'ACCESS_Q5.').replace(b'port_q8.py',b'port_p.py')==src(P/'port_p.py',prior)
assert bind.replace(b'port_q8',b'port_p').replace(p.encode(),prior.encode())==src(B/'binding_q.py',
    'dc9799f0a2b6d5b350bf62e56d5a61a43572b564d5c3fb08c67f4dadd7c0dd56')
assert terms.replace(b'port_q8.py',b'port_p.py').replace(p.encode(),prior.encode())==src(B/'dt_terms_q.py',
    '73db8b7bd869b134a05dca426caac2bb1d0b66d917d8942370367842e5afc2f2')
print('4 sources, original files and control/software pins retained; only access names, links and separate book aliases')
binding,part=m._source()
a=binding.port
desk=binding.desk
assert part('port_q8.py')==(P/'port_q8.py',p) and part('binding_q8.py')==(B/'binding_q8.py',b)
assert part('dt_terms_q8.py')==(B/'dt_terms_q8.py',t)
assert Path(a.__file__)==P/'port_q8.py' and (a.PAGE,a.ACK)==('DT_CONTROL_ACCESS_Q5_r3.md','CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt')
assert m.load('dt_terms_check',*part('dt_terms_q8.py')).ENTRY==binding.ENTRY==p
assert binding.CODE_LINE=='DT29Q5_CODE '+p+' '+a.FILES+' '+a.j.BASE
assert binding.SLOT_PREFIX=='DT29Q5_SLOT DenseTNT control-supervise P12_DT_29Q05 P12_DT_29Q_AUDIT05 2 172800'
assert a.dt.outgoing(a.index())==binding.KEY
obs=src(D/'dt_obs_q5/pid_start_q.py','1fd51b1c0e42d4ada9907bb1edb6c6e4a2c2d8eb8ee41d54d609be5d66b8f602')
assert b'P12_DT_29Q05_PID' in obs and b'P12_DT_29Q_PID_AUDIT05' in obs and b'_annex' not in obs
print('Q05 business #2, original observation #1 and r3 page names distinct')
record=json.loads(src(D/'dt_reservation_29q5.json','f9c458aa8874decdadc0b01a0d69866926988e39813492b5970a9ed04ab617d1'),object_pairs_hook=unique)
expected=m.reservation()
exact(json.loads(json.dumps(expected)),record)
record['row']=tuple(record['row'])
for when in (m.admit,m.last):
    decision,echo=m._projection(binding,when)
    exact(echo,record)
    desk.committed(decision.choice,m.CELL,record,when)
    assert desk.dense_delta(decision.choice,record,when,m.py)['resources']==record['resources']
print('original reservation exact at both included endpoints; no debit')
reject(lambda:a.file(P/'port_q8.py',prior),'software')
reject(lambda:a.file(P/'port_p.py',p),'software')
reject(lambda:a.dt.outgoing(dict(a.index(),sequence=1)),'business-index')
for edge in (m.admit-1,m.end):
    reject(lambda:m._projection(binding,edge),'admission')
try:exact(dict(record,cpu=23),expected)
except AssertionError:print('rejected wrong CPU')
else:raise AssertionError('wrong CPU accepted')
print('six rejected; no ticket, private page, live access, request or issue')
