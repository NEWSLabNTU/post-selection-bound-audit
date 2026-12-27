"""PC only. Run python -I -B -X utf8 wait_p6_s08.py again after a PC interruption."""
import datetime, hashlib, json, msvcrt, os, re, subprocess, sys, time, traceback
from pathlib import Path

D = Path(__file__).resolve().parents[1]
T = D.parents[2]
S = D.parent
C = D/'code/p6'
W = D/'records/wait_p6_s08'
O = D/'p6_s08'
W.mkdir(exist_ok=True)
P1 = S/'line_todo_20261211/p1/DRAFT_READ_P1_WAYFORMER_WOMD08_142.sh'
A = S/'seed08_prep_20261211/set'
CFG = A/'womd-s20261008-v1-application-corrected.json'
APP = A/'application_womd-s20261008-v1.json'
PIN = {
 P1:'fc10ca29ce7fe0f1ee057d8c80d096dde261161dce45456a0170433b0098350b',
 CFG:'c6b369b613ac4ad82cb5373315a0139184f34aa1e8e21e5adf226a3933cacfcd',
 APP:'2482b63f6d6cd192efde198e3536c674b625202bf859b4a3927a5b34b88f71dd',
 C/'make_p6.py':'39536e56e73981b2d29bbcc16a194ea7d5dfd9fe4a43fcece73c027a2f9c4a15',
 C/'emit.py':'8a0af91a54a43095ba5e750e242947e3f3d0a600b3fd10e58941bbd3f8972071',
 C/'land.py':'4682de6dca8c8e9438965d0d5f36445db869aefd30b7dbfd6291a40bca2d6f21'}
HOST = {142:('10.2.15.142',T/'cl471_wayformer_training/remote/ssh142.py'),
        241:('10.4.42.241',T/'cl131_post_seed2_tools/phase_b/ssh_log.py')}
B = 33554432
def sha(x): return hashlib.sha256(x).hexdigest()
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
def log(*a):
    with (W/'events.log').open('a',encoding='utf8') as f:
        print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'),*a,file=f,flush=True)
def save(p,x):
    if p.exists(): check(p.read_bytes()==x,'different file '+str(p))
    else:
        with p.open('xb') as f: f.write(x)
    return p
def pins():
    for p,h in PIN.items(): check(sha(p.read_bytes())==h,'digest '+str(p))
def ssh(n,script,partial=False):
    ip,tool = HOST[n]
    while True:
        r=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(tool),ip,'--timeout','1200' if partial or n==241 else '200','--script',str(script)],
            stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        m=re.search(rb'\[ssh_log\] #(\d+) host=[\d.]+ rc=(\S+)',r.stdout[-200:])
        if not m and b'FileExistsError' in r.stderr and b'd.mkdir()' in r.stderr:
            time.sleep(3)
            continue
        check(m and not r.returncode,repr((r.stdout[-180:],r.stderr[-400:])))
        d=tool.parent/(tool.stem+'_log' if n==142 else 'ssh_log')/('%04d_%s'%(int(m[1]),ip))
        meta=json.loads((d/'meta.json').read_bytes())
        data=(d/'stdout.txt').read_bytes()
        err=(d/'stderr.txt').read_bytes()
        check(meta['request_sha256']==sha(script.read_bytes()) and meta['stdout_sha256']==sha(data) and meta['stderr_sha256']==sha(err),'SSH record mismatch')
        rc=meta['rc']
        log(n,script.name,d.name,rc,len(data))
        if rc==0: return data,err,True
        check(rc in (255,'timeout') and not re.search(rb'REFUSED|Traceback|Permission denied|Host key verification failed|AssertionError|No space left',err+data[:800]),repr((err[-500:],data[-200:] if not partial else b'')))
        log('DISCONNECTED',n,err[-180:])
        if partial: return data,err,False
        if n==241: return b'',b'',False
        time.sleep(60)

def wait():
    while True:
        pins()
        x,e,_=ssh(142,P1)
        if re.fullmatch(rb'WAIT_FINAL_RECEIPT \d+\s*',x):
            log(x.decode().strip())
            time.sleep(300)
            continue
        check(x.startswith(b'P1_TERMINAL_CKPT_VERIFIED '),repr((x[:500],e[-500:])))
        row=json.loads(x.split(b' ',1)[1])
        name='epoch=150-bf41ce3af9768476e.ckpt'
        check(row['run']=='f41ce3af9768476eb73998c11e868ab3' and row['checkpoint']=='/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/checkpoints/'+name,'terminal identity')
        save(W/'terminal.txt',x)
        log('P1_PASS',row)
        return name,row

def download(man):
    tar=O/'transfer.tar'
    while True:
        old=tar.read_bytes() if tar.exists() else b''
        # Original emitter checks the entire input before releasing any bytes.
        body=("MANIFEST_JSON = %r\n__name__='resume'\n"%man.decode()).encode()+(C/'emit.py').read_bytes()
        body+=('''
buf=io.BytesIO()
if emit(json.loads(MANIFEST_JSON),buf,sys.stderr): sys.exit(3)
raw=buf.getvalue()
offset=%d
if offset>len(raw) or hashlib.sha256(raw[:offset]).hexdigest()!=%r: sys.exit("REFUSED prefix")
print("TAR",len(raw),hashlib.sha256(raw).hexdigest(),file=sys.stderr,flush=True)
sys.stdout.buffer.write(raw[offset:])
'''%(len(old),sha(old))).encode()
        script=save(W/('emit_from_%d.sh'%len(old)),b"set -eu\nnice -n 19 /usr/bin/python3 -I -S -B - <<'PY'\n"+body+b"\nPY\n")
        data,err,ok=ssh(142,script,True)
        if data:
            with tar.open('ab') as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
        log('PC_BYTES',len(old)+len(data))
        if ok:
            raw=tar.read_bytes()
            check(('TAR %d %s'%(len(raw),sha(raw))).encode() in err.splitlines(),'export hash')
            p6.check_tar(raw,json.loads(man))
            return raw
        time.sleep(60)

def inspect(total):
    code="""
import os,json,hashlib
from pathlib import Path
p=Path('/mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s08')
if not os.path.ismount('/mnt/evo') or p.resolve()!=p: raise RuntimeError('mount or path')
v=os.statvfs(str(p.parent))
free=v.f_bavail*v.f_frsize
t=p/'transfer.tar'
r=p/'LANDING_RECEIPT.json'
m=p/'MANIFEST.json'
if any(x.is_symlink() for x in (t,r,m,p/'files')): raise RuntimeError('link')
parts=[]
if t.exists():
    with t.open('rb') as f:
        for b in iter(lambda:f.read(33554432),b''): parts.append([len(b),hashlib.sha256(b).hexdigest()])
print(json.dumps(dict(free=free,parts=parts,receipt=r.read_bytes().hex() if r.exists() else '',manifest=hashlib.sha256(m.read_bytes()).hexdigest() if m.exists() else '')))
"""
    script=save(W/'read_s08_241.sh',(p6.PY241+" -I -B - <<'PY'\n"+code+"\nPY\n").encode())
    while True:
        x,e,ok=ssh(241,script)
        if ok: break
        time.sleep(60)
    state=json.loads(x)
    log('241',state['free'],state['parts'])
    check(state['receipt'] or state['free']>=20_000_000_000+2*total,'insufficient /mnt/evo space')
    return state

def main():
    global p6
    log('START',os.getpid(),sha(Path(__file__).read_bytes()))
    pins()
    sys.path.insert(0,str(C))
    import make_p6 as p6
    inspect(0)
    name,row=wait()
    pins()
    args=('20261008',CFG,PIN[CFG],PIN[APP],name,row['sha256'],row['bytes'])
    if not O.exists(): p6.manifest(*args,O)
    else:
        ref=W/('manifest_check_%d'%time.time_ns())
        p6.manifest(*args,ref)
        save(O/'MANIFEST.json',(ref/'MANIFEST.json').read_bytes())
    man=(O/'MANIFEST.json').read_bytes()
    doc=json.loads(man)
    log('MANIFEST',sha(man))
    inspect(row['bytes'])
    raw=download(man)
    log('PC_PASS',len(raw),sha(raw))
    folder=O/'to_241'
    if not folder.exists(): p6.chunks(O,O/'transfer.tar','s08')
    else:
        ref=W/('chunks_check_%d'%time.time_ns())
        ref.mkdir()
        save(ref/'MANIFEST.json',man)
        p6.chunks(ref,O/'transfer.tar','s08')
        for f in (ref/'to_241').iterdir(): save(folder/f.name,f.read_bytes())
    want=[[len(raw[i:i+B]),sha(raw[i:i+B])] for i in range(0,len(raw),B)]
    save(W/'chunks.json',json.dumps(want,indent=1).encode())
    while True:
        state=inspect(len(raw))
        parts=state['parts']
        check(parts==want[:len(parts)],'241 chunk mismatch')
        if state['receipt']:
            receipt=bytes.fromhex(state['receipt'])
            r=json.loads(receipt)
            check(parts==want and r['status']=='pass' and r['label']=='s08' and r['manifest_sha256']==state['manifest']==sha(man) and r['tar_sha256']==sha(raw),'receipt mismatch')
            check([(x['name'],x['sha256']) for x in r['files']]==[(x['name'],x['sha256']) for x in doc['files']],'receipt file mismatch')
            save(O/'LANDING_RECEIPT.json',receipt)
            log('DONE',len(parts),len(r['files']),sha(receipt))
            return
        check(not state['manifest'],'manifest exists without receipt')
        script=folder/('append_%02d.sh'%len(parts) if len(parts)<len(want) else 'finish.sh')
        x,e,ok=ssh(241,script)
        if not ok:
            time.sleep(60)
            continue
        check(b'LAND_RC 0' in x.splitlines() and (b'CHUNK_' in x or b'LANDED files=' in x),repr((x[-500:],e[-500:])))
        log('241_ACK',script.name)

if __name__=='__main__':
    with (W/'lock').open('a+b') as lock:
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        try: main()
        except BaseException:
            log('STOP',traceback.format_exc())
            raise
