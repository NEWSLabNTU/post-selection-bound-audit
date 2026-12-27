"""Offline accounting differential. No operator ticket, site, model or evaluation."""
from pathlib import Path
from dataclasses import asdict
import sys
from unittest.mock import patch,MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parent))
import authority_pc as pc, site_resources as sr
from site_custody import need,sha,pack,parse
from admission import Reservation,growth
from parent import Ticket,Snapshot,room
G=2**30
K,A=sr.ORIGIN['K6'],sr.ORIGIN['a02']
T=('DenseTNT-CL1330-T1-fixture','d'*64,8881,321)
def reject(f):
    try:f()
    except (ValueError,KeyError,TypeError):return
    raise AssertionError('accepted conflicting evidence')

def run():
    assert len(pc.pins())==98
    folder=pc.here.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log/10341_10.4.42.241'
    admin=(folder/'stdout.txt').read_bytes()
    assert sha(admin)=='0d961843aff720d14acbdae30a7b7a8a0eee6038d201351e3fe0a95b5b2ecf34'
    rows=admin.splitlines()
    k,a,m=(parse(r.split(b' ',1)[1]) for r in rows[15:18])
    avail=m['available']
    kc=k['RssAnon']+sum(k['banks'].values())
    ac=a['RssAnon']
    assert (kc,ac)==(m['K6credit'],m['a02credit'])
    assert K[2:]==(k['pid'],k['tick']) and A[2:]==(a['pid'],a['tick'])
    assert len(k['banks'])==3 and k['VmSwap']==a['VmSwap']==0
    keys={name:bytes([i])*32 for i,name in enumerate(('K6','a02','T1','live_T1'),11)}
    pins={n:sha(v) for n,v in keys.items()}
    released=dict(status='released',cap=0,exit_evidence='c'*64)
    base=[
        dict(role='K6',pid=K[2],tick=K[3],status='running',banks=True,on_exit='reserve',cap=94*G,envelope='dense'),
        dict(role='T1',status='outstanding',cap=70*G,envelope='dense'),
        dict(role='a02',pid=A[2],tick=A[3],status='running',on_exit='reserve',cap=20*G,envelope='own.a02'),
        dict(role='WF',envelope='own.WF',**released)]
    reject(lambda:pc.protected(base,dict(pins,K6=pins['a02'])))
    reject(lambda:pc.protected([dict(base[0],on_exit='release'),*base[1:]],pins))
    p=dict(boot='synthetic',reservations=pc.protected(base,pins))
    r={x['role']:x for x in p['reservations']}
    scope=dict(resources=p,issued_ns=10)
    t=Ticket(sha(pack(scope)),'E9-TEST',(13,12,11),3,1e-6,20*G,60,1250,100000,20,600,'0'*64)
    root=MagicMock()
    raw=pack(dict(root=str(root),scope=scope,ticket=asdict(t)))+b'\n'
    (root.parent/'grant.json').read_bytes.return_value=raw
    tags={'K6':K,'a02':A,'T1':T}
    def build(key,**over):
        live=key=='live_T1'
        role='T1' if live else key
        name,keypin,pid,tick=tags[role]
        d=dict(attempt=t.attempt,context=t.context,boot=p['boot'],grant_sha=sha(raw),
            role=role,source_attempt=name,source_pin=keypin,pid=pid,tick=tick,
            handoff_sha='b'*64,secret=keys[key].hex(),issued_ns=20)
        if live:d.update(detach_sha='a'*64)
        else:d.update(exit_sha='f'*64,rc=0)
        d.update(over)
        return pack(d)+b'\n'
    for invalid in (dict(boot='old'),dict(context='0'*64),dict(pid=9),dict(tick=99),
                 dict(role='T1'),dict(rc=1),dict(rc=False),dict(source_pin='7'*64),dict(issued_ns=51),
                 dict(secret=keys['a02'].hex()),dict(grant_sha='1'*64),dict(source_attempt=A[0])):
        reject(lambda:sr.validate_release(build('K6',**invalid),t,r['K6'],p['boot'],sha(raw),50))
    reject(lambda:sr.validate_live(build('live_T1',tick=None),t,r['T1'],p['boot'],sha(raw),50))
    mem={}; notices={}
    occupied={K[2]:(K[3],1,k['RssAnon'],True),A[2]:(A[3],1,ac,True)}
    def lookup(_,n):
        if n not in notices:raise FileNotFoundError
        return notices[n]
    def active(pid):
        if pid not in occupied:raise FileNotFoundError
        return occupied[pid]
    def test(available,cpus=t.cpu_set):
        x=sr.current_claims(root,t,p,mem,50)
        ext=growth(sr.reserved(x,Reservation))
        snap=Snapshot(available,ext,{},cpus,True,True,True,True,50)
        free,_,_,ok=room(t,snap,{},1,50)
        return free,ok
    with patch.object(sr,'read_notice',lookup),patch.object(sr,'status',active),\
         patch.object(sr,'banks',lambda _:tuple(k['banks'].items())),patch.object(sr,'gone',lambda pid:pid not in occupied):
        initial=test(avail)
        assert initial==(-20122149392,False)
        notices['release_a02.json']=build('a02')
        assert test(avail)==initial and not mem
        occupied.pop(A[2])
        notices.clear()
        assert test(avail+ac)==initial
        notices['release_a02.json']=build('a02',rc=1)
        assert test(avail+ac)==initial
        notices['release_a02.json']=build('a02')
        early=test(avail+ac)
        assert early==(1352687088,True) and test(avail+ac,())[1] is False
        assert test(avail+ac-early[0]-1)[1] is False
        notices.clear()
        reject(lambda:test(avail+ac))
        mem.clear()
        occupied[A[2]]=(A[3],1,ac,True)
        occupied.pop(K[2])
        assert test(avail+kc)==initial
        notices['release_K6.json']=build('K6')
        second=test(avail+kc)
        assert second==(5647654384,True)
        # Do not infer a credit for an active T1 before the unique detached worker is matched.
        occupied[T[2]]=(T[3],1,10*G,True)
        assert not test(avail+kc-10*G)[1]
        notices['live_T1.json']=build('live_T1')
        assert test(avail+kc-10*G)==second
        occupied.pop(T[2])
        assert test(avail+kc)==second
        notices['release_T1.json']=build('T1',tick=T[3]+1)
        reject(lambda:test(avail+kc))
        notices['release_T1.json']=build('T1')
        assert test(avail+kc)==(second[0]+70*G,True)
        notices['release_a02.json']=build('a02')
        assert test(avail+kc)==(second[0]+70*G,True)
        occupied.pop(A[2])
        assert test(avail+kc+ac)==(avail+kc+ac-22*G,True)
        assert len(mem)==4
        # A handback never adds memory to the current sample, even if a PID is later reused.
        occupied[T[2]]=(T[3]+1,1,8*G,True)
        assert test(22*G)==(0,True)
        assert test(22*G-1)==(-1,False)
        occupied.clear();mem.clear()
        del notices['live_T1.json']
        notices['release_T1.json']=build('T1',tick=None)
        assert test(22*G)==(0,True)
        print('Synthetic differential PASS, 98-file readback, no issuance or station')
        print('10341 memory gap bytes',initial[0],'CPU minimum idle percent',min(int(s.split()[14]) for s in rows[5:8]))
        print('If released memory is fully reflected and CPU ready, bytes left for a02-first, K6-first',early[0],second[0])
        print('Verified unknown/invalid evidence, PID, CPU, one-byte boundary, K6-to-T1, detach and real return rules')
if __name__=='__main__':run()
