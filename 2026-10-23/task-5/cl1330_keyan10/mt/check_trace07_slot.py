"""Only check the new PC-to-original-operator slot boundary, using in-memory fixture data."""
import hashlib, json, sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
assert hashlib.sha256((here/'slot_trace07_139.py').read_bytes()).hexdigest()=='998bf35fdb9330be10227dd677688727cc017df510c6ed89409922f906881b18'
import slot_trace07_139 as pc
pc.verify_previous()
pkg='bf6e7e686f8ae2c16c715ed7950b9423419d41fc16acc3bfef5185d3e6a1c1bf'
manifest='71cdbf9e6c989841bdd4d85021e41e10ebd7c318038b0539ed1a1393de44d0e7'
old=pc.MT/'locate'
new=pc.BUNDLE
for loc,name,pin,n in [(old,'TRACE.sha256','fe25f5da90bb2b34bcc35dc0bcc213d2b3e95ab8cd5b2d5b5034719f04cecf2f',16),
                       (new,'REVIEW.sha256',manifest,20)]:
    index={}
    for row in pc.exact(loc/name,pin).decode().splitlines():
        h,k=row.split('  ')
        assert k==Path(k).name and k not in index
        index[k]=h
        pc.exact(loc/k,h)
    assert len(index)==n
    print(name,len(index))
a=json.loads(pc.exact(old/'FILES','69bda2eff03d879ea184d888dbd9c778f627833e7184fc43340c8620f78d5e82'))
b=json.loads(pc.exact(new/'FILES',pkg))
assert len(b)==10 and set(b)-set(a)=={'sharing139.py'} and not set(a)-set(b)
assert [k for k in a if b[k]!=a[k]]==['outer30.py']
assert (old/'collect30.py').read_bytes()==(new/'collect30.py').read_bytes()
for k,h in b.items():
    assert index[k]==h
print('deployed delta: outer30 + sharing139. Identical numeric and collection paths')
sys.path.insert(0,str(new))
import sharing139 as origin
# Exercise clock conversion, host budget, uncharged growth and a non-integral CPU quota.
e=1798000000000000000
r=dict(state='READY',run='MT139-CL1311-07-a01',start08=pc.START,issue08=pc.ISSUE,
       closed08='c'*64,epoch_ns=e,boot='00000000-0000-0000-0000-000000000000',
       gpu=pc.GPU,driver='580.105.08',ram=pc.RAM+12345,free_mib=pc.MIB+999,
       cores=2.5,id=[40]*3,wa=[5]*3,si=[0]*3,so=[0]*3,bi=[200]*3,bo=[100]*3,
       space=2<<30,inodes=500,fd=1024,load1=47.5)
test_review=pc.sha(b'NOT A REAL REVIEW')
def check(x):
    raw=pc.pack(x)
    slot=pc.slot(raw,pc.sha(raw),test_review,pkg,12345,999)
    return origin.ticket(slot,raw,pkg,test_review)
s=check(r)
assert s['from_ns']==e and s['until_ns']==e+2400*10**9 and s['reserve_ns']==600*10**9
for change in (dict(state='PENDING'),dict(state='DEFERRED'),dict(state='STOP'),dict(issue08='0'*64),
               dict(ram=pc.RAM+12344),dict(free_mib=pc.MIB+998),dict(so=[1,2,3])):
    try: check(dict(r,**change))
    except ValueError: continue
    raise AssertionError('unexpected acceptance')
print('slot -> original ticket compatible, 7 refusals, 139 clock only. No ticket written or sent.')
