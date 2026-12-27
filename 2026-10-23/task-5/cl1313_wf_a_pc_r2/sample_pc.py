"""PUBLIC-ONLY one-shot sample. No installed programs or private files."""
import os,sys,time,json,hashlib,base64,zlib,secrets
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from pipes_pc import ROLES,PEERS,Pipes,wire,need,sha,remote
B=D/'sample'
B.mkdir()
def save(key,x):
    with (B/(key+'.json')).open('xb') as f:
        f.write(wire(x))
        f.flush()
        os.fsync(f.fileno())
session=secrets.token_hex(32)
program=(D/'public_only.py').read_bytes()
need((D/'link/cipher.py').read_bytes().rstrip() in program)
blob=base64.b64encode(zlib.compress(program,9)).decode()
cmds={r:remote(r,"-c 'import base64,zlib;exec(zlib.decompress(base64.b64decode(b\""+blob+"\")))' "+r+' '+session) for r in ROLES}
save('request',dict(session=session,program=sha(program),at=time.time_ns()))
jobs=Pipes(cmds,save,sample=True)
def record(r,stage):
    p=jobs.jobs[r]
    line=p.stderr.readline(8192)
    if not line.startswith(b'{'):
        print(r,stage,'no administrative frame',line[:180])
        raise ValueError('HOLD')
    x=json.loads(line)
    ident=x['identity']
    need(ident==dict(role=r,pid=ident['pid'],uid=1000090,host=PEERS[ROLES.index(r)],session=session))
    save(r+'_'+stage,x)
    return x
try:
    offers={}
    for r in ROLES[::-1]:
        jobs.start(r)
        offers[r]=record(r,'offer')
        pub=offers[r]['offer']
        need(pub['source'] is (r=='export') and pub['spec']==dict(hosts=list(PEERS),route='pc-pipes-tls13',pair=session,seed=0,limits=[4096,66],seconds=90))
    ch=sha(wire([offers[r]['offer'] for r in ROLES]))
    for r in ROLES[::-1]:
        b=wire(offers[ROLES[1-ROLES.index(r)]]['offer'])+b'\n'
        fd=jobs.writers.pop(r)
        try:need(os.write(fd,b)==len(b))
        finally:os.close(fd)
    h=hashlib.shake_256(b'CL1313 PUBLIC ONLY'+bytes.fromhex(session)).hexdigest(4096)
    expect=sha(bytes.fromhex(h))
    for r in ROLES:
        got=record(r,'receipt')
        need(got['identity']==offers[r]['identity'] and got['channel']==ch and got['sample']==expect)
        need(got['ack'] is True and got['closed'] is True)
finally:exits=jobs.waits()
save('verified',dict(channel=ch,session=session,exits=exits,sample=expect,at=time.time_ns()))
print('sample closed',ch)
