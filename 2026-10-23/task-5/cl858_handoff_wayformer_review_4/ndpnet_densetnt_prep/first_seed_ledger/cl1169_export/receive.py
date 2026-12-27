from pathlib import Path
import hashlib,sys,os,base64,zlib,time,json,shutil
D=Path('/home/thsxw/womd_recv_v1/ndpnet')
W=D/'.cl1169'
sys.path.insert(0,str(W))
import copier as c
from parts import entries,B
def run():
    assert os.nice(0)==19 and D.resolve()==D and W.resolve()==W
    before=c.budget(D)
    records=json.loads((W/'VERIFIED.json').read_bytes())
    data=sys.stdin.buffer.read()
    tag,expected,compressed,armored=data.rstrip(b'\n').split(b' ',3)
    assert tag.startswith(b'#')
    ident=tag[1:].decode('ascii')
    name,i=ident.rsplit('.',1)
    size,=[size for key,size,d in entries(records) if key==name]
    assert str(int(i))==i and 0<=int(i)*B<size
    packed=base64.b64decode(armored.replace(b'_s',b'/').replace(b'_p',b'+'),validate=True)
    c.check(c.H(packed)==compressed.decode(),'COMPRESSED_HASH')
    raw=zlib.decompress(packed)
    digest=c.H(raw)
    c.check(digest==expected.decode() and len(raw)==min(B,size-int(i)*B),'CHUNK_HASH')
    dest=W/(ident+'.part')
    if not c.existing(dest,len(raw),digest):
        tmp=W/(ident+'.in.'+str(time.time_ns()))
        c.exclusive(tmp,raw)
        c.check(c.sha(tmp)==digest,'DEST_SHA_STOP')
        c.budget(D)
        os.link(tmp,dest)
    c.exclusive(W/(ident+'.ok'),digest.encode())
    print('ACCEPT',ident,len(raw),digest,before,c.budget(D),flush=True)
run()
