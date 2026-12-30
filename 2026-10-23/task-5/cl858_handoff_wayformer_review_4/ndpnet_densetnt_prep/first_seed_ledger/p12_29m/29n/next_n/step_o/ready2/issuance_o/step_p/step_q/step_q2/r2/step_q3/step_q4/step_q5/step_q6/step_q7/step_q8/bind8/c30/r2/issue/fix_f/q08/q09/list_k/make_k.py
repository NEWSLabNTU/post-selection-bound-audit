"""Construct the reviewable per-attempt monitor delta, never issue or open a stream."""
import hashlib,sys,json,difflib
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    b=Path(p).read_bytes()
    assert sha(b)==h
    return b
def fresh(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert read(p,sha(b))==b
    print(p.name,len(b),sha(b))
here=Path(__file__).resolve().parent
m=json.loads(read(sys.argv[1],'fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb'))
original=read(*m['side/service_q3.py']).decode('utf8')
assert sha(original.encode())=='ccdb8079f9bac741e2407be4f7f1e72f92a52a21e602cdfd4a6ca3c5f4f085b0'
guard=read(*m['side/worker_q3.py'])
assert sha(guard)=='dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562'
assert "return ('meter-list'" in guard.decode().splitlines()[35]
def once(s,old,new):
    assert s.count(old)==1
    return s.replace(old,new)
out=once(original,'        self.tx=Journal(self.paths[-1])',"""        self.tx=Journal(self.paths[-1])
        self.list_reported=False
        self.software_root=Path(root)
        self.interpreter_roots=frozenset(v for v in sys.path if type(v) is str and os.path.isabs(v))""")
out=once(out,"self.record('parent',*self.decide('parent',*msg))","self.decide_and_record('parent',*msg)")
out=once(out,"self.record('child',*self.decide('child',kind,val,flags))","self.decide_and_record('child',kind,val,flags)")
extra='''
    def list_origin(self,value):
        # Lexical classification after a refusal. Never resolve, stat, open or log a name.
        if type(value) is not str or not value:
            return 'no-name'
        p=PurePosixPath(value)
        if not p.is_absolute() or '..' in p.parts or str(p)!=value:
            return 'noncanonical'
        if value=='/proc':
            return 'proc-unclassified'
        if self.software_root==p:
            return 'software-root'
        if self.software_root in p.parents:
            if value in self.dirs:
                return 'software-direct'
            if any(p in PurePosixPath(d).parents for d in self.dirs):
                return 'software-ancestor'
            return 'software-other'
        if value in self.interpreter_roots:
            return 'interpreter-search'
        if any(q==p or q in p.parents for q in self.libs):
            return 'interpreter-library'
        return 'other'

    def decide_and_record(self,who,kind,value,flags):
        category,ok=self.decide(who,kind,value,flags)
        try:
            self.record(who,category,ok)
        except PermissionError:
            if (kind=='list' and category=='imports' and not ok and not self.list_reported
                    and who in ('parent','child') and not self.tx.broken):
                self.list_reported=True
                self.tx.put('list-origin',who,self.list_origin(value),36,DECISION_LINE,
                            PARENT_LINE if who=='parent' else CHILD_LINE)
            raise
'''
out=once(out,'\ndef start(*,',extra+'\ndef start(*,')
for symbol,key in [('DECISION_LINE',"return 'imports',"),('PARENT_LINE',"self.decide_and_record('parent'"),('CHILD_LINE',"self.decide_and_record('child'")]:
    n,=[i for i,line in enumerate(out.splitlines(),1) if key in line]
    out=once(out,symbol,str(n))
    print(symbol,n)
compile(out,'service_q3.py','exec')
fresh(here/'service_q3.py',out.encode())
fresh(here/'service.diff',''.join(difflib.unified_diff(original.splitlines(True),out.splitlines(True),'09/service_q3.py','review/service_q3.py')).encode())
assert read(*m['side/service_q3.py'])==original.encode() and read(*m['side/worker_q3.py'])==guard
