"""Resumable, hash-verified transfer of the registered local mini/maps only."""
import os,sys,json,time,hashlib,posixpath
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path.cwd()/'work'/'ssh_deps'))
from remote_prepare import connect
OUT=Path('outputs/autobot_prepare_v1')
M=json.loads((OUT/'manifests/FILES.json').read_text())
SOURCE=Path(r'\\wsl.localhost\Ubuntu-22.04\home\thsxw\Wayformer-Nuplan-dataset')
ROOT='/root/autodl-tmp/autobot_prepare_v1'
pw=os.environ.pop('TASK_REMOTE_PASSWORD',None)
c=connect('connect.bjb2.seetacloud.com',52950,pw);s=c.open_sftp()
def command(cmd):
    _,o,e=c.exec_command(cmd);txt=o.read().decode();err=e.read().decode();status=o.channel.recv_exit_status()
    if status: raise RuntimeError(err)
    return txt
def mkdir(p):
    try:s.stat(p)
    except IOError:
        parent=posixpath.dirname(p)
        if parent and parent!=p:mkdir(parent)
        s.mkdir(p)
receipts=[];started=time.time()
for j,r in enumerate(M['files']):
    rel=r['relative_path'];assert rel.startswith('nuplan-v1.1/mini/') or rel.startswith('maps/')
    p=SOURCE/Path(rel);st=p.stat();assert st.st_size==r['bytes']
    dest=ROOT+'/raw/'+rel;part=dest+'.part';mkdir(posixpath.dirname(dest))
    try: stat=s.stat(dest)
    except IOError:stat=None
    if stat:
        assert stat.st_size==r['bytes'];offset=r['bytes']
    else:
        try:offset=s.stat(part).st_size
        except IOError:offset=0
        assert offset<=r['bytes']
        # Partial-prefix proof before resuming; only new preparation output is writable.
        if offset:
            h=hashlib.sha256()
            with p.open('rb') as f:
                remain=offset
                while remain:
                    b=f.read(min(8<<20,remain));h.update(b);remain-=len(b)
            rh=command("head -c "+str(offset)+" '"+part+"' | sha256sum").split()[0]
            assert h.hexdigest()==rh,'partial prefix mismatch'
        with p.open('rb') as src,s.open(part,'ab' if offset else 'wb') as dst:
            dst.set_pipelined(True);src.seek(offset);last=time.time()
            while True:
                b=src.read(1<<20)
                if not b:break
                dst.write(b);offset+=len(b)
                if time.time()-last>=20:
                    print('TRANSFER',j+1,len(M['files']),rel,offset,r['bytes'],flush=True);last=time.time()
        assert s.stat(part).st_size==r['bytes'];s.rename(part,dest)
    rh=command("sha256sum '"+dest+"'").split()[0]
    assert rh==r['sha256'],'transferred hash differs'
    assert p.stat().st_mtime_ns==st.st_mtime_ns and p.stat().st_size==st.st_size
    receipts.append(dict(relative_path=rel,bytes=r['bytes'],sha256=rh,verified=True))
    (OUT/'TRANSFER_RECEIPTS.json').write_text(json.dumps(dict(files=receipts,complete=len(receipts)==len(M['files'])),indent=1))
    print('VERIFIED',j+1,len(M['files']),rel,flush=True)
for p in sorted((OUT/'manifests').glob('*')):
    if p.is_file():s.put(str(p),ROOT+'/manifests/'+p.name)
print('MINI_AND_MAPS_TRANSFER_COMPLETE',sum(r['bytes'] for r in receipts),round(time.time()-started,1),flush=True)
s.close();c.close()
