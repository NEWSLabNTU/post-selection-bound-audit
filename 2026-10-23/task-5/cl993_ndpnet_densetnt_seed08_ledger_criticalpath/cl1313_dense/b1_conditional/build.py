from pathlib import Path
import hashlib,ast,sys,json,difflib
p,d,v,bridge=map(Path,sys.argv[1:])
def put(x,b):
    x.parent.mkdir(parents=True,exist_ok=True)
    with x.open('xb') as o:o.write(b)
def h(b):return hashlib.sha256(b).hexdigest()
def read(x,pin):
    b=x.read_bytes()
    assert h(b)==pin,x
    return b
old='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
mm=json.loads(read(p/'MANIFEST.B1',old))
a=d/'package'
diff=[]
def alter(file,src,x,y):
    assert src.count(x)==1,(file,x)
    res=src.replace(x,y)
    diff.extend(difflib.unified_diff(src.decode().splitlines(True),res.decode().splitlines(True),'r2/'+file,'CL1313/'+file))
    return res
for k,pin in mm.items():
    b=read(p/k,pin)
    if k=='boot.py':
        b=alter(k,b,b"    if len(sys.argv)==4:\n        supervise()",b"""    ok(domain=='B1')
    import floor08
    floor08.verify_ticket(T,roots,len(sys.argv)==4)
    if len(sys.argv)==4:
        supervise()""")
    elif k=='control.py':
        b=alter(k,b,b'            ok(len(self.budgets)==2)',b'''            import floor08
            active_leave=floor08.verify_ticket(b.T,b.roots,False)
            ok(len(self.budgets)==2)''')
        b=alter(k,b,b'v.leave==(30_000_000_000,15_000_000_000)[i]',b'v.leave==active_leave[i]')
    put(a/k,b)
    mm[k]=h(b)
mm['floor08.py']=h((a/'floor08.py').read_bytes())
put(a/'MANIFEST.B1',(json.dumps(mm,sort_keys=True,indent=2)+'\n').encode())
new=h((a/'MANIFEST.B1').read_bytes())
s=read(v/'parameters_r2.py','6bc5807fb9673555c2012789be860d5ab25e339cbbcdcd99fd57cc30bd2f1f41')
s=alter('parameters.py',s,old.encode(),new.encode())
s=alter('parameters.py',s,b"domain in ('B1','B2')",b"domain=='B1'")
s=alter('parameters.py',s,b'        leave=[30_000_000_000,15_000_000_000]',b'''        import floor08
        leave,scratch=floor08.policy(t,roots,True)''')
s=alter('parameters.py',s,b"        scratch=t['scratch'];index=t['index']",b"        index=t['index']")
put(d/'parameters.py',s)
b=read(bridge/'transfer.py','d39354624cda49c3ce02a128e7e0f969bbfe17072202cec3cf8786a7884759a9')
put(d/'bridge/transfer.py',alter('bridge/transfer.py',b,old.encode(),new.encode()))
put(d/'DELTA.diff',''.join(diff).encode())
print(new)
