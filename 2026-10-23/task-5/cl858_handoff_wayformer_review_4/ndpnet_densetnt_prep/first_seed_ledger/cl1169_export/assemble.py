from pathlib import Path
import os,time,json,hashlib,sys
import copier as c
from parts import B,entries
D=Path('/home/thsxw/womd_recv_v1/ndpnet')
W=D/'.cl1169'
def main():
    assert os.nice(0)==19
    config=(W/'VERIFIED.json').read_bytes()
    assert c.H(config)=='baf775430d56601a7f7775eae45d6794b700f1a5acb6dc87d657312d2db733e5'
    spec=json.loads(config)
    for name,size,digest in entries(spec):
        final=D/name
        print('AWAIT',name,flush=True)
        for n in range((size+B-1)//B):
            marker=W/(name+'.'+str(n)+'.ok')
            while not marker.is_file() or marker.stat().st_size!=64:time.sleep(3)
        start=time.monotonic()
        before=c.budget(D)
        written=0
        if not c.existing(final,size,digest):
            part=W/(name+'.assembling')
            if os.path.lexists(part):c.regular(part)
            if not part.exists():c.exclusive(part,b'')
            with part.open('rb') as prev,part.open('ab',buffering=0) as out:
                offset=part.stat().st_size
                c.check(offset<=size,'CONFLICT_SIZE')
                for n in range((size+B-1)//B):
                    key=name+'.'+str(n)
                    b=(W/(key+'.part')).read_bytes()
                    c.check(len(b)==min(B,size-n*B) and c.H(b)==(W/(key+'.ok')).read_text(),'DEST_SHA_STOP')
                    keep=max(0,min(len(b),offset-n*B))
                    if keep:c.check(prev.read(keep)==b[:keep],'CONFLICT_PART')
                    if keep<len(b):
                        c.budget(D)
                        c.check(out.write(b[keep:])==len(b)-keep,'short write')
                        written+=len(b)-keep
                os.fsync(out.fileno())
            c.check(c.sha(part)==digest,('DEST_SHA_STOP',name))
            c.budget(D)
            os.link(part,final)
        c.receipt(D,final,size,digest,before,written,start,'CL1170 PC relay')
    print('READY_TO_SEAL',flush=True)
    while not (W/'all_verified.ok').is_file():time.sleep(3)
    c.land(D,spec)
if __name__=='__main__':main()
