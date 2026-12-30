"""Offline only. No source path is emitted, no business import or real requester."""
import sys,ast,hashlib,json,types,collections,pathlib
from pathlib import Path
def raw(p,h):
    b=Path(p).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
def module(data):
    m=types.ModuleType('test')
    exec(compile(data,'review.py','exec'),vars(m))
    return m
H=Path(__file__).resolve().parent
im=json.loads(raw(sys.argv[1],'fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb'))
s=raw(*im['side/service_q3.py'])
w=raw(*im['side/worker_q3.py'])
c=raw(H/'service_q3.py','f977bc47f7a378cbcb7c84bc60ad502a71e245fd78fad95f3166e6c418971534')
a,b,W=map(module,(s,c,w))
def methods(data):
    cls,=[x for x in ast.parse(data).body if isinstance(x,ast.ClassDef) and x.name=='Gate']
    return {x.name:ast.dump(x) for x in cls.body if isinstance(x,ast.FunctionDef)}
x,y=methods(s),methods(c)
assert {k for k in x if x[k]!=y[k]}=={'__init__','audit','receive'}
assert set(y)-set(x)=={'list_origin','decide_and_record'}
assert a.GUARD==b.GUARD==hashlib.sha256(w).hexdigest()
assert a.prefix(w,('/fake/unit','1'*64,'mock'))==b.prefix(w,('/fake/unit','1'*64,'mock'))
print('AST decide, record, deny, authority, account, guard prefix unchanged')
class Recorder:
    broken=False
    def __init__(self):self.rows=[]
    def put(self,*row):self.rows.append(row)
def gate(m):
    g=m.Gate.__new__(m.Gate)
    g.guard=W
    g.libs=()
    g.interpreter_roots=frozenset(['/fake/search'])
    g.dirs={'/fake/software/namespace/module'}
    g.software_root=pathlib.PurePosixPath('/fake/software')
    g.tally=collections.Counter()
    g.tx=Recorder()
    g.errors=[]
    g.serial=0
    g.list_reported=False
    g.pid=23
    g.lock=m.threading.RLock()
    g.ready=True
    g.ended=False
    return g
def check(g,who,v):
    try:
        if who=='parent':g.audit('os.listdir',(v,))
        else:g.receive((json.dumps([g.serial+1,23,'list',v,0])+'\n').encode())
        return True
    except PermissionError as e:
        assert e.args==('account-denied',)
        return False
cases=[('/fake/software/namespace/module',None),('/fake/software/namespace','software-ancestor'),
       ('/fake/software','software-root'),('/fake/software/namespace/link','software-other'),
       ('/fake/search','interpreter-search'),('','no-name'),('/proc','proc-unclassified'),
       ('/fake/private/sentinel','other'),('../','noncanonical')]
for who,src in [('parent',309),('child',325)]:
    for value,tag in cases:
        old,new=gate(a),gate(b)
        assert check(old,who,value)==check(new,who,value)==(tag is None)
        assert old.tally==new.tally and old.errors==new.errors
        if tag is None:
            assert old.tx.rows==new.tx.rows==[]
            continue
        assert new.tx.rows[:-1]==old.tx.rows==[('decision',who,'imports',False,new.serial)]
        assert new.tx.rows[-1]==('list-origin',who,tag,36,252,src)
        assert not check(new,who,value)
        assert [r[0] for r in new.tx.rows]==['decision','list-origin','decision']
        assert '/fake' not in repr(new.tx.rows)
        assert b'list-origin' in b.line([1,'0'*64,1,*new.tx.rows[1]])
    for v in ('/proc','/proc/other',''):
        prev,nxt=[gate(m).decide(who,'meter-list',v,0) for m in (a,b)]
        assert prev==nxt==('existing-meter',who=='child' and v=='/proc')
print('18 parent and child cases match, 16 repeated denials retain original events, no duplicate origin; 6 meter cases match')
assert W.event('os.listdir',('/proc',))==('list','/proc',0)
for name in ('psutil','psutil._pslinux','psutil._common'):
    env={'__name__':name,'event':W.event}
    exec("def call(p):return event('os.listdir',(p,))",env)
    assert env['call']('/proc')==('meter-list','/proc',0)
    assert env['call']('/proc/other')==('list','/proc/other',0)
print('meter stack classification 7/7, synthetic events only')
assert c==raw(H/'service_q3.py','f977bc47f7a378cbcb7c84bc60ad502a71e245fd78fad95f3166e6c418971534')
assert s==raw(*im['side/service_q3.py']) and w==raw(*im['side/worker_q3.py'])
print('PASS')
