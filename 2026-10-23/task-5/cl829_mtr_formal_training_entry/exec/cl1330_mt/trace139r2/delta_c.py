"""PC-only synthetic C timing delta. Uses original administrative receipt, no network."""
from pathlib import Path
from unittest.mock import patch
import sys,types,json
w=Path(__file__).resolve().parent
sys.path.insert(0,str(w))
if sys.platform=='win32':
    for n in ('pwd','resource'):sys.modules[n]=types.ModuleType(n)
import wire139 as wire,sharing139 as s,outer30 as o
from bound import enc,sha
def reject(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('did not stop')
pkg=sha((w/'FILES').read_bytes())
review=b'fixture only'
slot=dict(run=s.old.RUN,seed='07',start08=s.START,issue08=s.ISSUE,boot=s.BOOT,epoch_ns=s.NOW,
 resource_sha=s.JOINT,package=pkg,budget_sha=sha(review),sample_sha=s.SAMPLE,sample_mib=6718,
 margin_mib=5570,trace_mib=12288,trace_bytes=16*s.G,upper_bound=False,other_unfunded_bytes=0,
 other_unfunded_mib=0,continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True,
 from_ns=s.NOW,until_ns=s.NOW+2400*10**9,reserve_ns=600*10**9,parent_pid=4021607,parent_tick=1141562446,
 c_pid=3217429,c_tick=1142361740,c_mib=6444,c_budget_mib=12288,c_bytes=24*s.G,windows=731,actions=438340)
def package(z):
    old=Path.read_bytes
    def read(p):
        if p==w/'fslot':return enc(z)
        if p==w/'freview':return review
        return old(p)
    with patch.object(Path,'read_bytes',read):
        return wire.issue_payload(pkg,w/'freview',sha(review),w/'fslot',sha(enc(z)))
cmd,order=package(slot)
assert order.encode() in cmd and b'MT_CL1330_TRACE_07' in cmd
for k,v in [('c_tick',1),('c_bytes',0),('c_budget_mib',6444),('other_unfunded_mib',7525),('windows',732)]:
    reject(lambda:package(dict(slot,**{k:v})))
print('joint -> synthetic slot -> order in memory; identity, RAM, C growth, other commitment and count stops OK')
obs=dict(gpu=s.CARD,driver=s.DRIVER,ram=40*s.G,free_mib=18132,c_mib=6444,id=[75]*3,cores=32,
         wa=[0]*3,bi=[0]*3,bo=[0]*3,si=[12,0,0],so=[0]*3,space=2*s.G,fd=1024,inodes=200)
assert s.fits(obs)
for k,v in [('free_mib',18131),('c_mib',6443),('ram',40*s.G-1),('c_mib',12289)]:assert not s.fits(dict(obs,**{k:v}))
print('C reflected once, both full RAM allocations, one-unit deficits rejected')
data={'certificate_produce.pid':3217429,'PARENT':4021607,
      'certificate_produce.task':dict(stage='certificate_produce',parent=4021607,start=s.START)}
def fake(p,*args):return enc(data.get(p.name))
def proc(p):
    tick=1141562446 if p.parent.name=='4021607' else 1142361740
    return b'0 (fixture) S 4021607 '+b'0 '*17+str(tick).encode()
def query(args,**kw):
    if 'pid,used_gpu_memory' in str(args):return '1, 900\n3217429, 6444'
    return '0, '+s.CARD+', '+s.DRIVER+', 0'
with patch.object(s,'read',fake),patch.object(s,'boot',lambda:s.BOOT),patch.object(s,'old_locks',lambda:None), \
     patch.object(Path,'read_bytes',proc),patch.object(Path,'stat',lambda p:types.SimpleNamespace(st_uid=1000090)), \
     patch('os.path.lexists',return_value=False),patch('subprocess.check_output',query), \
     patch.object(s,'sample',lambda:obs),patch('time.time_ns',return_value=s.NOW+1):
    assert s.resident()==6444 and s.live(slot,True)==obs
    s.live(slot,False)
    with patch('os.path.lexists',side_effect=lambda p:p.name=='certificate_produce.exit'):reject(lambda:s.live(slot,False))
    with patch.object(s,'boot',lambda:'changed'):reject(s.active)
    with patch('time.time_ns',return_value=slot['until_ns']-1):reject(lambda:s.live(slot,True))
    data['PARENT']=100
    reject(s.active)
assert 'CLOSED.json' not in Path(w/'outer30.py').read_text()
print('same C process through admission and in-flight; stage change, reboot, time exhaustion and parent mismatch stop OK')
