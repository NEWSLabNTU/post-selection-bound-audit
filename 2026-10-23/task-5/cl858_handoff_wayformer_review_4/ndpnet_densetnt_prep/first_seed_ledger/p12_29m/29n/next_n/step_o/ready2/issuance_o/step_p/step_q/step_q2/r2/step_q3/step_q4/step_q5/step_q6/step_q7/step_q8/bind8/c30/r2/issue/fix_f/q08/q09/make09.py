"""Local only. Build the review version or pin the controller's actual registration.
No SSH, private files, live program entry point, grant, debit or assignment."""
from pathlib import Path
import hashlib,json,types,re,sys,difflib
X=Path(__file__).resolve().parent
O=X.parent
T=O.parents[5].parents[18]
def need(v):
    if not v:raise ValueError('binding')
def h(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
    need(p.resolve(strict=True)==p and p.stat().st_nlink==1)
    b=p.read_bytes()
    need(h(b)==pin)
    return b
def load(p,b):
    m=types.ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(b,str(p),'exec',dont_inherit=True),vars(m))
    return m
def wire(o):return (json.dumps(o,indent=2,sort_keys=True)+'\n').encode()
def sole(s,a,b):
    need(s.count(a)==1)
    return s.replace(a,b)
def serial(s):
    return s.replace('29Q08','29Q09').replace('AUDIT08','AUDIT09').replace('ND08_','ND09_').replace('FOREGROUND_08','FOREGROUND_09')
def create09(*,stage=None,register_pin=None,admitted=None):
    old=load(O/'pack08i.py',read(O/'pack08i.py','0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295'))
    orig,files,hashes=old.original()
    inv=old.bridge().inventory()
    need(T==old.T)
    draft=stage is None
    if draft:
        need(register_pin is None and admitted is None)
        stage='UNASSIGNED'
        root=X/'review'
    else:
        need(re.fullmatch('30[A-Z][A-Z0-9]{0,5}',stage) and stage!='30I')
        need(re.fullmatch('[a-f0-9]{64}',register_pin) and type(admitted) is int)
        filename='P12_ND_29Q09_'+stage+'_register.json'
        reg=old.parse(read(old.ROOT/'records'/filename,register_pin))
        need(reg['admitted_ns']==admitted and reg['cpu']==23 and reg['row'][:3]==['NDPNet',86400,32<<30])
        need(reg['row'][3]<=admitted<reg['row'][4] and reg['expires_ns']==reg['row'][4]+86400*10**9)
        root=X/('candidate_'+stage)
    need(not root.exists())
    epoch='P12_ND_29Q09_E'+stage
    main=old.parse(read(O/'fixed/ordinary08.json','eff2ff48593d45b0747c320c633d2a05a4a613a60c795328600d1b372cda42ec'))
    image=old.parse(read(O/'image08i.json',old.MAP))
    outs={}
    diff=[]
    def one(name,b,was=None):
        need(name not in outs)
        if isinstance(b,str):b=b.encode()
        if name.endswith('.py'):compile(b,name,'exec')
        if was is not None:
            diff.extend(difflib.unified_diff(was.decode().splitlines(True),b.decode().splitlines(True),fromfile='prior/'+name,tofile=name))
        outs[name]=b
        return h(b)
    for k,n in [('side','side4.py'),('phase','phase.py')]:
        need(main[k]==image[k] and files[k].count(b'P12_ND_29Q08')==1)
        b=files[k].replace(b'P12_ND_29Q08',b'P12_ND_29Q09')
        main[k]=image[k]=[(root/n).relative_to(T).as_posix(),one(n,b,files[k])]
    mp=one('ordinary09.json',wire(main))
    ip=one('image09.json',wire(image))
    worker='side/worker_q3.py'
    need(image[worker]==inv['W'] and files[worker]==read(T/inv['W'][0],inv['W'][1]))
    fg=serial(orig.decode()).replace('P12_ND_29Q09_E30I',epoch)
    fg=sole(fg,'def run(a,software,pins):','''def side09(software,pins,previous,oldS,Y):
    # The transport excludes a duplicate. The original verified installation supplies the bytes.
    key='side/worker_q3.py'
    need(key not in software and set(pins)==set(software)|{key},'transport')
    need('worker_q3.py' in previous,'worker')
    worker=previous['worker_q3.py']
    need(type(worker) is bytes and h(worker)==oldS.GUARD==pins[key]==Y.PINS['worker_q3.py'],'worker-pin')
    side={k[5:]:b for k,b in software.items() if k.startswith('side/')}
    side['worker_q3.py']=worker
    return side

def run(a,software,pins):''')
    fg=sole(fg,"    side={k[5:]:b for k,b in software.items() if k.startswith('side/')}"+'\n    soft=',"    side=side09(software,pins,previous,oldS,Y)\n    soft=")
    fp=one('foreground09.py',fg,orig)
    j0=read(O/'join08i.py',old.JOIN)
    j=serial(j0.decode()).replace('P12_ND_29Q09_E30I',epoch).replace('D=HERE.parents[5]','D=HERE.parents[7]')
    j=j.replace("d=HERE/'fixed'","d=HERE.parents[1]/'fixed'").replace("d/'ordinary08.json'","HERE/'ordinary09.json'").replace('eff2ff48593d45b0747c320c633d2a05a4a613a60c795328600d1b372cda42ec',mp)
    j=j.replace("folder=HERE/'release'","folder=HERE.parents[1]/'release'").replace("Y.verify(HERE/'fixed/side')","Y.verify(HERE.parents[1]/'fixed/side')")
    j=j.replace('proposed08','proposed09').replace('bind08','bind09')
    j=sole(j,'P12_ND_29Q09_30I_register.json','P12_ND_29Q09_'+stage+'_register.json')
    if draft:
        j=sole(j,'    global _approved',"    global _approved\n    raise ValueError('review only, no registration')")
        j=j.replace('eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7','UNASSIGNED').replace('1798605573803999200','None')
    else:
        j=sole(j,'eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7',register_pin)
        j=sole(j,'1798605573803999200',str(admitted))
    jp=one('join09.py',j,j0)
    p0=read(O/'pack08i.py','0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295')
    p=serial(p0.decode()).replace('08i.','09.').replace('D=HERE.parents[5]','D=HERE.parents[7]').replace('j.bind08','j.bind09')
    p=sole(sole(sole(p,old.JOIN,jp),old.MAIN,fp),old.MAP,ip)
    p=sole(p,'def compose(fields):','''def validate_transport(request):
    # Mirror the actual unchanged wrapper before a consumption marker can be created.
    path=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
    guard=types.ModuleType('reviewed_wrapper')
    guard.__file__=str(path)
    exec(compile(get(path,WRAP),str(path),'exec',dont_inherit=True),vars(guard))
    text=request.decode('utf-8','replace')
    need(HOST in guard.HOSTS and not guard.DENY.search(text))
    for match in guard.RM.findall(text):
        need(all(any(t.startswith(p) for p in guard.ALLOWED_RM) for t in match.split()[1:] if not t.startswith('-')))
    return request
def compose(fields):''')
    p=sole(p,'    src,raw,pins=original()',"""    src,raw,pins=original()
    key='side/worker_q3.py'
    need(set(raw)==set(pins) and h(raw[key])==pins[key])
    raw={k:v for k,v in raw.items() if k!=key}""")
    p=sole(p,"    return (HEAD+body+","    request=(HEAD+body+")
    p=sole(p,'def bridge():','    return validate_transport(request)\ndef bridge():')
    bp=one('pack09.py',p,p0)
    s0=read(O/'dispatch08i.ps1','79460a3e7b69f47234ea3aa1777517ce7142bceffa35eb1d17c8816459e722b1')
    s=serial(s0.decode()).replace('pack08i.py','pack09.py').replace('$i -lt 17','$i -lt 19').replace(h(p0),bp)
    if draft:s=sole(s," $ErrorActionPreference='Stop'\n $topQ="," $ErrorActionPreference='Stop'\n throw 'review only'\n $topQ=")
    one('dispatch09.ps1',s,s0)
    one('revision.diff',''.join(diff))
    one('manifest.txt',''.join(k+' '+h(outs[k])+'\n' for k in ('dispatch09.ps1','pack09.py','foreground09.py','image09.json','join09.py')))
    root.mkdir()
    for n,b in outs.items():
        with (root/n).open('xb') as f:need(f.write(b)==len(b))
        need(read(root/n,h(b))==b)
    print('review only, no assigned control or registration' if draft else 'candidate pinned, no issuance')
    return root
if __name__=='__main__':
    need(len(sys.argv)==1)
    create09()
