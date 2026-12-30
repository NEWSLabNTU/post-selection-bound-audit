import hashlib,sys,json,re,time
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[18]
K=T/'cl_mainline_coord_resume_20261226/takeover'
def rel(p):return 'T5\\'+str(p.relative_to(T))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(b):
    if not b:raise ValueError('mismatch')
def main():
    top,old=map(Path,json.load(sys.stdin))
    order=K/'ND_CUSTODY_JOIN_29Q8.md'
    ack=K/'CLAIMS_ND_CUSTODY_JOIN_29Q8.txt'
    h='3d1b6a56b245371c0f6c8dec236070952357d4544e5208a12b2360a87d87d46a'
    ah='26f63dd6a2e0386fe9fb6eacd4ad0bd34592abe37e808e79751b7c7d38a81f3c'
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
    pre=D.parents[11]/'preflight'
    need(req.read_bytes()==b'NDPNet|control-supervise|P12_ND_29Q06|P12_ND_29Q_AUDIT06|1')
    entries=[]
    for root in ('/home/thsxw/cl131/','/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/'):
        entries+=['READ | pc | '+root,'NOWRITE | pc | '+root+' # local guard only [C1][C6]']
    claims=[]
    items=[(w,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
           (pre/'hold.ps1','86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'),
           (D/'dispatch8.ps1','0e98f613eab6c9aa92e80baba65a0ff2788f1d96aa68ad4822095a44b77c3673'),
           (D/'pack8.py','a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8'),
           (D.parents[1]/'foreground6_r3.py','bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e'),
           (order,h),(ack,ah),(D/'ordinary8.json','f99c106f46464234b9a4a5c8115345a4ec4372dc0747d43b267c27efc3c6a5b1'),
           (D/'PLAN8.txt','44739091e06bdf184807c053827dd7ce27ce94d4ceb77e5d1d374729cc6e719a'),
           (req,digest(req)),(D/'join8.py','d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042'),(D/'local8.json','c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8')]
    for i,(p,pin) in enumerate(items,1):
        need(p.resolve(strict=True)==p and digest(p)==pin)
        claims.append('C%d | %s | %s | %s'%(i,'exec' if (i<=5 or i==11) else 'sha',rel(p),pin))
        entries.append('CHECK | pc | '+rel(p))
        if (i<=5 or i==11):entries.append('RUN | '+('241' if i==5 else 'pc')+' | '+rel(p))
    entries.append('FORBID | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log')
    for name,pin in json.loads((D/'ordinary8.json').read_bytes()).values():
        need(digest(T/name)==pin)
        entries.append('READ | pc | '+rel(T/name))
    for name,pin in json.loads((D/'local8.json').read_bytes()).values():
        need(digest(T/name)==pin)
        entries.append('READ | pc | '+rel(T/name))
    for path in ('/home/thsxw/womd_recv_v1/ndpnet','/home/thsxw/P12_ND_29O01/P12_ND_29Q06/view.json'):
        entries+=['READ | pc | '+path,'NOWRITE | pc | '+path+' # Literal source and control names for local comparison only [C6][C11]']
    token=top/'P12_ND_29Q06.consumed'
    for p in [old,old/'ssh_log',old/'ssh_log.py',old/'binding',old/'exclusive',top,top/'exclusive',top/'binding',log,token,top/'request.sh']+[top/n for n in ['ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','mapped_29q06.json','two_original_29q06.json','holder.json','review.json','desk.json','registry.json','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt']]:
        entries.append('READ | pc | '+rel(p))
    for p in [old/'exclusive',top/'exclusive',token,log,top/'request.sh',top/'ACCESS_Q8.md',top/'ACCESS_Q8.md.nowfill',top/'CLAIMS_ACCESS_Q8.txt',top/'gate8.txt',top/'draft8.pin']:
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
    import types
    j=types.ModuleType('verified_eight')
    j.__file__=str(D/'join8.py')
    exec(compile((D/'join8.py').read_bytes(),j.__file__,'exec'),vars(j))
    inv=j.inventory()
    original,facts,locks,ref,paths,pins,landing=j.globals_registry(inv)
    sizes,side,support,parent=j.maps(inv,json.loads((top/'mapped_29q06.json').read_bytes()),(top/'two_original_29q06.json').read_bytes())
    need(len(sizes)==2 and len(side)==3 and len(support)==9 and len(parent)==3)
    for val in [landing,*paths.values()]:
        entries+=['READ | 241 | '+val,'NOWRITE | 241 | '+val+' # Original scope under later authority [C6][C11]']
    lines=['# NDPNet dedicated local preparation [C6][C7]',
           'Tier 1 - preflight inventory for original custody [C6][C9]',
           'Action: none',
           '{{NOW}} Taipei. P12_ND_29Q06 P12_ND_29Q_AUDIT06 1 control-supervise [C6][C10].',
           'Local holder preserves locks and identities for the original wrapper and log readback [C1][C2][C3].',
           'The issuer must separately bind the full command, approved inputs, physical read names, derived audit paths and atomic allocation under the original authority before dispatch [C4][C5][C6].',
           'No business authority, member access or real dispatch is granted by this attachment [C6][C7].',
           'Historical software identity is verified against the original readbacks. Renew resource and observer authority before issue [C6][C11][C12].',
           'The nine source names and landing marker require an independent current scope. The reference location and final observer names remain unfilled [C5][C6][C11].',
           'SUPERSEDED-OK ssh_log.py Dedicated identical wrapper with shared log forbidden [C1][C6].',
           f+'access',*entries,f,f+'claims',*claims,f]
    doc=top/'ACCESS_Q8.md'
    if sys.argv[1]=='draft':
        with doc.open('xb') as out:out.write(('\n'.join(lines)+'\n').encode())
        with (top/'draft8.pin').open('xb') as out:out.write(digest(doc).encode())
    else:
        pair(doc,top/'CLAIMS_ACCESS_Q8.txt')
        actual=doc.read_text(encoding='utf8').splitlines()
        need(re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',actual[3])==lines[3])
        need(actual[:3]+actual[4:]==lines[:3]+lines[4:])
    print('access entries observed=%d expected=%d identities observed=12 expected=12'%(len(entries),len(entries)))
if __name__=='__main__':
    try:main()
    except BaseException as err:
        import traceback
        print('STOP',type(err).__name__,traceback.extract_tb(err.__traceback__)[-1].lineno)
        sys.exit(1)
