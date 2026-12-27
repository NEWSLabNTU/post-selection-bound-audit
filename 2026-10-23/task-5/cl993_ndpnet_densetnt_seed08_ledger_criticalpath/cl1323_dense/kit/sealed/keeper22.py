"""Original 118 custodian. B3 has no command-line entry in this program."""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from full60 import *

def same_parent(meta):
    pid=os.getppid()
    need(pid==meta['pid'] and sha(Path('/proc/%d/cmdline'%pid).read_bytes())==meta['cmd'])
def materialize(t,th,j):
    key=key_open(t)
    f,end,n,allocated=t['ranges'][j]
    event=doc(loc(j,'.ready'))
    need(event['part']==j and event['ticket']==th)
    ix=record(t,th,j,event['rows'],event['phases'])
    sizes=event['signatures']
    need([ident(window(e[0]),size) for e,_,size,_ in ix['layout']]==sizes)
    p=loc(j,'.sealed');q=R/p.name
    capacity(t,j,True,allocated)
    need(not os.path.lexists(q))
    r=pack(key,ix,p)
    verify(key,r,p,False)
    sig=ident(p,r['size'])
    capacity(t,j,True,allocated+p.stat().st_blocks*512)
    remote=upload(r,p,q)
    domain()
    verify(key,r,q,True)
    need(remote==ident(q,r['size'],True) and sig==ident(p,r['size']))
    r.update(nas=str(q),remote=remote,source=sizes,local=sig,ready=sha(encode(event)))
    # Exact index and receipt survive on private D1; a second authenticated
    # encrypted copy of the index is the first frame of every remote batch.
    save(loc(j,'.verified'),signed(key,r))
    need(unsign(key,doc(loc(j,'.verified')))==r)
    same_parent(doc(AREA/'start'));stable()
    sys.stdout.buffer.write(encode(dict(part=j,verified=sha(read(loc(j,'.verified'))),sha256=r['sha256'])))
def catalogue(t,th):
    key=key_open(t)
    parts=[]
    for j in range(len(t['ranges'])):
        evidence=doc(loc(j,'.released'))
        need(evidence['rc']==0 and evidence['part']==j and evidence['ticket']==th)
        receipt=unsign(key,doc(loc(j,'.verified'),evidence['verified']))
        need(receipt['index']['part']==j and receipt['index']['ticket']==th)
        parts.append([j,evidence['verified'],receipt['sha256'],sha(encode(evidence))])
    return dict(assignment=t['assignment'],ticket=th,parts=parts,root=str(R),ranges=t['ranges_sha'])
def traversal(t,th,catalogue_pin):
    key=key_open(t)
    cat=catalogue(t,th)
    need(sha(encode(cat))==pin(catalogue_pin))
    for j,h,dg,_ in cat['parts']:
        stable();domain()
        r=unsign(key,doc(loc(j,'.verified'),h))
        event=doc(loc(j,'.ready'),r['ready'])
        need(r['index']==record(t,th,j,event['rows'],event['phases']))
        q=R/loc(j,'.sealed').name
        need(r['nas']==str(q) and r['sha256']==dg)
        yield from decrypt(key,r,q,True)
def close(t,th):
    same_parent(doc(AREA/'20261008.2/spawn'))
    cat=catalogue(t,th)
    save(AREA/'catalogue',cat)
    for b in traversal(t,th,sha(encode(cat))):
        need(sys.stdout.buffer.write(b)==len(b))
    sys.stdout.buffer.flush()
    same_parent(doc(AREA/'20261008.2/spawn'))

def b3_once(authority,th,expected_close,expected_catalogue,consume):
    """Import-only 118 interface. Caller authenticates the reviewed grant, verifies
    all producer and B2 closes, binds the one-use transport and supplies the approved
    original-order consumer. No independent permission or transfer here."""
    need(sys.executable==PY and sys.flags.isolated and sys.dont_write_bytecode)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    t=check_ticket(th)
    need(authority.verified_118_b3_lease(TAG,S,th,pin(expected_close),pin(expected_catalogue)) is True)
    need(read(BASE/'issue/rc')==b'0\n')
    end=doc(AREA/'complete');need(end['ticket']==th and end['manifest']==t['manifest'])
    ex=doc(AREA/'20261008.2/exit',end['receipts']['20261008.2'])
    need(ex['rc']==0 and ex['result']==expected_close)
    o=doc(AREA/'20261008.2/result',expected_close)['output']
    need(o['catalogue']==expected_catalogue and o['rows']==3299254 and o['route']==t['route'])
    read(AREA/'catalogue',expected_catalogue)
    need(o['storage']=='full60' and o['bytes']==RAW*3299254)
    save(AREA/'b3.once',dict(ticket=th,close=expected_close,cat=expected_catalogue))
    pos=0;full=hashlib.sha256()
    for block in traversal(t,th,expected_catalogue):
        full.update(block)
        need(len(block)%RAW==0 and consume(pos,block)==len(block))
        pos+=len(block)
    need(pos==3299254*RAW and full.hexdigest()==o['full'])
    return pos,full.hexdigest()

def main():
    need(sys.executable==PY and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and Path(__file__).resolve()==CODE/'keeper22.py')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    mode,th,arg=sys.argv[1:]
    t=check_ticket(th)
    manifest=doc(CODE/'MANIFEST.B1',t['manifest'])
    for name in ('keeper22.py','full60.py','batch08.py'):read(CODE/name,manifest[name])
    if mode=='seal':
        same_parent(doc(AREA/'start'))
        j=int(arg);need(0<=j<len(t['ranges']) and str(j)==arg)
        save(loc(j,'.once'),dict(ticket=th,part=j,pid=os.getpid()))
        materialize(t,th,j)
    else:
        need(mode=='close' and arg=='all')
        same_parent(doc(AREA/'20261008.2/spawn'))
        save(AREA/'close.once',dict(ticket=th,pid=os.getpid()))
        close(t,th)
if __name__=='__main__':main()
