"""Lab Drive public sample only. Authenticated SSH pipes. No plaintext file, payload log or private key export."""
import sys,time,subprocess,hashlib,shlex,uuid,threading,datetime
from pathlib import Path
from relay import Stream,ensure,canon
from handoff import forward_meta
base=Path(__file__).resolve().parent
t5=base.parents[2]
sys.path[:0]=[str(t5/'cl820_labdrive_loader/exec'),str(t5/'cl131_post_seed2_tools/phase_b')]
import transport,ssh_log
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp():return datetime.datetime.now().astimezone().isoformat()
def inputs():
    for line in (base/'sample_pins.txt').read_text().splitlines():
        _,_,p,h=line.split(' | ')
        ensure(sha((t5/p[3:]).read_bytes())==h)
    code=b'\n'.join((base/f).read_bytes() for f in ['sealed.py','relay.py','vault.py','public_sample.py'])
    compile(code,'sample','exec')
    return code
def argv(host,pair,code):
    loader='import sys,hashlib;b=sys.stdin.buffer.read(%d);assert hashlib.sha256(b).hexdigest()==%r;exec(compile(b,"public_sample","exec"))'%(len(code),sha(code))
    args=['/usr/bin/python3','-IB','-c',loader,host,pair]
    if host=='118':return transport.ssh('118',args)
    ensure(host=='241' and '10.4.42.241' in ssh_log.HOSTS)
    return [str(transport.SYSTEM_SSH),'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ForwardAgent=no','-o','ClearAllForwardings=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241',shlex.join(transport.SAFE_ENV+args)]
def prepare():
    code=inputs()
    pair=sha(uuid.uuid4().bytes)
    commands=[argv(h,pair,code) for h in ('118','241')]
    for c in commands:
        for t in [code.decode(),c[-1]]:
            ensure(not ssh_log.DENY.search(t) and not ssh_log.RM.findall(t))
    return code,pair,commands
def main():
    code,pair,cmds=prepare()
    with (base/'sample_receipt.txt').open('x',encoding='utf8') as log:
        def note(*a):print(*a,file=log,flush=True)
        note(stamp(),pair,sha(code),'both command and script guards clear')
        ps=[]
        end=time.time()+85
        try:
            pipes=[]
            for c in cmds:
                note(stamp(),c[-2],sha(canon(c)))
                p=subprocess.Popen(c,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
                ps.append(p)
                io=Stream(p.stdout,p.stdin,end)
                io.put(code)
                pipes.append(io)
            msgs=[io.receive(8192,end) for io in pipes]
            pubs=[]
            for m,host in zip(msgs,['newslab-118-server','newslab-server-241']):
                x=m['public']
                ensure(m['host']==host and m['user']=='thsxw' and x['source']==(host=='newslab-118-server'))
                ensure(x['spec']==dict(profile='DenseTNT-CL1313-LabDrive-public-sample',pair=pair,seed=0,limits=[4096,4096],seconds=60))
                ensure(set(x)=={'spec','keys','source'} and len(bytes.fromhex(x['keys']))==64)
                pubs.append(x)
                note(stamp(),host,'thsxw',sha(canon(x)))
            for io,x in zip(pipes,reversed(pubs)):io.send(x,8192,end)
            h=forward_meta(*pipes,pair,end,True)
            a,b=[io.receive(8192,end) for io in pipes]
            note(stamp(),'observed',a,b)
            ensure(a==b and a['channel']==sha(canon(pubs)) and a['drive']==h and len(a['ciphertext'])==2)
            ensure(a['bytes']==35 and a['payload']=='e8dd3a87bf163e0947167e280d0e46284eb7dccebbbf47bdf16e3c915d7eada2' and a['ack']=='df43a11b65d15a2df7300c9a31933cfa20f6c75c6391bbcd52d362d79efdd4f9')
            for p in ps:ensure(p.stdout.read(1)==b'')
        finally:
            for p in ps:
                p.stdin.close()
                rc=p.wait(timeout=90)
                err=p.stderr.read()
                note(stamp(),'outer',rc,'stderr bytes',len(err),'sha',sha(err),err[:400] if rc else b'')
        ensure(len(ps)==2 and all(p.returncode==0 for p in ps))
        note(stamp(),'MATCH LAB DRIVE PUBLIC SAMPLE ONLY')
if __name__=='__main__':main()
