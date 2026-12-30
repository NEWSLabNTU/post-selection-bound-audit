import hashlib,sys,json,re,time
from pathlib import Path
D=Path(__file__).resolve().parent.parent
T=D.parents[16]
K=T/'cl_mainline_coord_resume_20261226/takeover'
def rel(p):return 'T5\\'+str(p.relative_to(T))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(b):
    if not b:raise ValueError('mismatch')
def main():
    top,old=map(Path,json.load(sys.stdin))
    order=K/'P12_REAL_ADMISSION_29Q6.md'
    ack=K/'CLAIMS_P12_REAL_ADMISSION_29Q6.txt'
    h='679d4c2eff3d9b8758260ade3ddd281efc297514fe62a1ff7ef93f948017282b'
    ah='d35677d98b5b404fc92fb9844c6811cbb16ed34843f1d6250897d21bdead84b1'
    need(digest(order)==h and digest(ack)==ah)
    def pair(x,y):
        a=y.read_text(encoding='utf-8-sig').splitlines()
        need(a[-1]=='RESULT: PASS' and a[1]=='draft sha256 after fill: '+digest(x))
    pair(order,ack)
    f=chr(96)*3
    req=top/'scope.txt'
    w=top/'ssh_log.py'
    log=top/'ssh_log'
    call=log/'0001_10.4.42.241'
    pre=D.parents[9]/'preflight'
    need(req.read_bytes()==b'NDPNet|control-supervise|P12_ND_29Q06|P12_ND_29Q_AUDIT06|1')
    entries=[]
    for root in ('/home/thsxw/cl131/','/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/'):
        entries+=['READ | pc | '+root,'NOWRITE | pc | '+root+' # local guard only [C1][C6]']
    claims=[]
    items=[(w,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
           (pre/'hold.ps1','86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'),
           (D/'dispatch6_r2.ps1','3cb1c50d6367ca59fd0365edf1e6d3823e518b07c9f9f36b9836363e57b488d8'),
           (D/'pack6_r3.py','4174e6d202a3505e5224968de2bbc9eea354c1a5a7ea86f6e28e289e03b2b1c7'),
           (D/'foreground6_r3.py','bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e'),
           (order,h),(ack,ah),(D/'ordinary.json','558a42f7984214e4d71ef31b6a00824cd9114f96b9a8d81cbb67c5d569a04c74'),
           (D/'PLAN6.txt','4cacbfd73c1473d0e75de03a5dadb30f725b57e85c176a7dcfbe3845ee4d5c1d'),
           (req,digest(req))]
    for i,(p,pin) in enumerate(items,1):
        need(p.resolve(strict=True)==p and digest(p)==pin)
        claims.append('C%d | %s | %s | %s'%(i,'exec' if i<=5 else 'sha',rel(p),pin))
        entries.append('CHECK | pc | '+rel(p))
        if i<=5:entries.append('RUN | '+('241' if i==5 else 'pc')+' | '+rel(p))
    entries.append('FORBID | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log')
    for name,pin in json.loads((D/'ordinary.json').read_bytes()).values():
        need(digest(T/name)==pin)
        entries.append('READ | pc | '+rel(T/name))
    token=top/'P12_ND_29Q06.consumed'
    for p in [old,old/'ssh_log',old/'ssh_log.py',old/'binding',old/'exclusive',top,top/'exclusive',top/'binding',log,token,top/'request.sh']+[top/n for n in ['holder.json','review.json','desk.json','registry.json','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt']]:
        entries.append('READ | pc | '+rel(p))
    for p in [old/'exclusive',top/'exclusive',token,log,top/'request.sh',top/'ACCESS_Q.md',top/'ACCESS_Q.md.nowfill',top/'CLAIMS_ACCESS_Q.txt',top/'gate.txt',top/'draft.pin']:
        entries.append('WRITE | pc | '+rel(p))
    for p in [log/'index.jsonl',call]+[call/n for n in ('request.txt','stdout.txt','stderr.txt','meta.json')]:
        entries.extend([a+' | pc | '+rel(p) for a in ('READ','WRITE')])
    base='/home/thsxw/P12_ND_29O01/'
    work=base+'P12_ND_29Q06'
    for p in ['/','/home','/home/thsxw',base.rstrip('/'),base+'support_q3',base+'support_q3/parent',base+'support_q3/outer.py',base+'side_q4',base+'t5','/dev/null','/usr/bin/env','/usr/bin/taskset','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python']:
        entries.append('READ | 241 | '+p)
    entries+=['NOWRITE | 241 | '+base.rstrip('/')+' # Existing root remains in place. Writes confined to listed new descendants [C5][C6]',
              'NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # Interpreter execution without updating the executable [C3][C5]']
    for name in ('service_q3.py','worker_q3.py','deploy_q2.py'):
        entries.append('READ | 241 | '+base+'side_q4/'+name)
    for name in ('live_q2.py','parent_inproc.py','client_q.py','parent_q.py','control_q2.py','join2.py','kit_o.py','events_p.py'):
        entries.append('READ | 241 | '+base+'support_q3/parent/'+name)
    for line in (pre/'SOFTWARE.tsv').read_text(encoding='ascii').splitlines():
        mode,_,name,_=line.split('\t')
        entries.append('READ | 241 | '+base+'t5/'+name)
        if mode=='private':entries.append('WRITE | 241 | '+base+'t5/'+name)
    for n in ('','/programs','/programs/owner_p.py','/programs/owner_q2.py','/programs/control_joint.py','/view.json','/foreground')+tuple('/foreground/'+v+'.json' for v in ['reserved','began','end','limits','hold']):
        entries.extend([a+' | 241 | '+work+n for a in ('READ','WRITE')])
    lines=['# NDPNet dedicated local preparation [C6][C7]',
           'Tier 1 - preflight inventory for original custody [C6][C9]',
           'Action: none',
           '{{NOW}} Taipei. P12_ND_29Q06 P12_ND_29Q_AUDIT06 1 control-supervise [C6][C10].',
           'Local holder preserves locks and identities for the original wrapper and log readback [C1][C2][C3].',
           'The issuer must separately bind the full command, approved inputs, physical read names, derived audit paths and atomic allocation under the original authority before dispatch [C4][C5][C6].',
           'No business authority, member access or real dispatch is granted by this attachment [C6][C7].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper with shared log forbidden [C1][C6].',
           f+'access',*entries,f,f+'claims',*claims,f]
    doc=top/'ACCESS_Q.md'
    if sys.argv[1]=='draft':
        with doc.open('xb') as out:out.write(('\n'.join(lines)+'\n').encode())
        with (top/'draft.pin').open('xb') as out:out.write(digest(doc).encode())
    else:
        pair(doc,top/'CLAIMS_ACCESS_Q.txt')
        actual=doc.read_text(encoding='utf8').splitlines()
        need(re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',actual[3])==lines[3])
        need(actual[:3]+actual[4:]==lines[:3]+lines[4:])
    print('access entries observed=%d expected=%d identities observed=10 expected=10'%(len(entries),len(entries)))
if __name__=='__main__':
    try:main()
    except BaseException as err:
        import traceback
        print('STOP',type(err).__name__,traceback.extract_tb(err.__traceback__)[-1].lineno)
        sys.exit(1)
