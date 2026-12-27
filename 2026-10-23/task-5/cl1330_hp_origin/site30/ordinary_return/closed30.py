"""Single post-closure controller. Packet and its authorized digest arrive separately from PC."""
import hashlib,json,os,stat,subprocess,sys,socket,re,types
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
W=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
SITE=W/'q6_cl1330_a01'
ROOT=W/'formal/root'
NAMES=('RESULTS_MAIN.json','RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json')
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
INDEX='e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'
EXTRA={'paper_after30':'b69215836dc1badcd012b8bed5d74bf05789241fe8eba2cfbdb84eabe0d1a81e',
       'paper30':'0da43aa9dd1620be45e3ab64c00f38f16ecb59efd53b9b9c5a80e1ad9e0a0191'}
CODE=['outer/'+n+'.py' for n in ('exchange30','authority30','relay30')]
CODE+=['outer/site/custody30/'+n+'.py' for n in ('__init__','base','channel','local30')]
CODE+=['ac2/'+n+'.py' for n in ('q6','site_entry','ho_reader','config30','isolation','tables21','gain20')]
FILES=[SITE/'pins.json']+[SITE/n for n in CODE]+[ROOT/n for n in NAMES]
def need(ok):
    if not ok:raise RuntimeError('held')
def identity():
    need(os.getuid()==os.geteuid()==1000090 and os.getgid()==os.getegid()==1000001)
def plain(p,mode):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_nlink==1)
    need(s.st_uid==1000090 and stat.S_IMODE(s.st_mode)==mode and s.st_size>0)
    return (s.st_dev,s.st_ino)
def mounts():
    d={r.split()[4]:r.split()[5].split(',') for r in Path('/proc/self/mountinfo').read_text().splitlines()}
    return ({n for n in d if n.startswith(('/home/','/mnt/'))}==set(map(str,FILES))
            and all('ro' in d[str(p)] for p in FILES))
def check_packet(packet,sha):
    need(0<len(packet)<=65536 and H(packet)==sha)
    t=json.loads(packet)
    need(set(t)=={'binding','summary','closure','x'})
    b=t['binding']
    need(b['pid']==3296663 and re.fullmatch(re.escape(BOOT)+r':[0-9]+',b['birth']))
    need(b['ev']==str(W/'formal_launch/20261220T144254'))
    r=json.loads(bytes.fromhex(b['expected_json']))
    need(r['run_root']==str(ROOT) and r['run_dir']==str(W/'formal'))
    need(r['config_sha256']=='1b81ef948f6bc2c8ed00b3fcbc2010f5eb892a71fc6795f59a694773eaf7f36b')
    need(r['release_sha256']=='dcc2bd3aedb27bc064319097a8b984156cb2558f758840a8d4a287bd67a95abc')
    need(r['shared_log_start_line_sha256']=='7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5')
    return b,r
def guest():
    identity()
    need(mounts())
    args=json.loads(sys.stdin.buffer.read())
    packet=bytes.fromhex(args['packet'])
    b,r=check_packet(packet,args['sha'])
    need([list(plain(p,0o600 if p.parent==ROOT else 0o400)) for p in FILES]==args['objects'])
    idx=(SITE/'pins.json').read_bytes()
    need(H(idx)==INDEX)
    pins=json.loads(idx)
    for n in CODE:need(H((SITE/n).read_bytes())==pins[n])
    need(r['parent_sha256']==pins['ac2/ho_label.py'] and r['evidence_program_sha256']==pins['ac2/ho_evidence.py'])
    sys.path[:0]=[str(SITE/n) for n in ('outer','outer/site','ac2')]
    for n,d in EXTRA.items():
        raw=bytes.fromhex(args['src'][n])
        need(H(raw)==d)
        mod=sys.modules[n]=types.ModuleType(n)
        exec(compile(raw,n+'.py','exec'),mod.__dict__)
    import paper_after30 as paper,authority30 as A
    from q6 import Plan
    from site_entry import EXTENDED
    from isolation import Ordinary
    need(paper.NAMES==NAMES and A.ROOT==str(ROOT))
    plan=Plan(b['run'],r['release_sha256'],A.ORDER,A.LEAF,A.ROOT+'/WRITE_RECEIPT.json',
              (A.FORMAL,A.ROOT,A.FORMAL+'_launch',A.SITE,A.CACHE),EXTENDED)
    ns=Ordinary(plan,types.SimpleNamespace(isolated=lambda p:p==plan and mounts()))
    return paper.ordinary_return(args['sha'],packet,ns)
def host(source,packet,sha,src):
    identity()
    need(socket.gethostname()=='newslab-server-241')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    check_packet(packet,sha)
    need({k:H(bytes.fromhex(v)) for k,v in src.items()}==EXTRA)
    cmd=['/usr/bin/bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv','--cap-drop','ALL',
         '--proc','/proc','--dev','/dev','--tmpfs','/tmp','--chdir','/tmp','--setenv','LANG','C.UTF-8']
    for n in ('/usr','/etc/ld.so.cache','/etc/localtime'):cmd+=['--ro-bind',n,n]
    for k in ('bin','lib','lib64','sbin'):cmd+=['--symlink','usr/'+k,'/'+k]
    objs=[]
    for p in FILES:
        objs.append(plain(p,0o600 if p.parent==ROOT else 0o400))
        cmd+=['--ro-bind',str(p),str(p)]
    cmd+=['--','/usr/bin/python3','-IBS','-c',source+'\nsys.stdout.buffer.write(guest())']
    payload=json.dumps(dict(packet=packet.hex(),sha=sha,src=src,objects=objs)).encode()
    p=subprocess.run(cmd,input=payload,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,close_fds=True,cwd='/',
                     env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'})
    need(p.returncode==0 and 0<len(p.stdout)<=1048576)
    out=json.loads(p.stdout)
    need({'mm','primary','positive_k','delta_mm','S_comparison','supplement','scene'}<=set(out))
    need(set(out)<=set('mm primary positive_k delta_mm S_comparison supplement scene incomplete'.split()))
    sys.stdout.buffer.write(p.stdout)
