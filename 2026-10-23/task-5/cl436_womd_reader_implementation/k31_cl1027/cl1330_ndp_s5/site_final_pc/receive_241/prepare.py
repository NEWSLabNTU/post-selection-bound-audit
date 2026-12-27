"""Offline receiver only. No SSH, signing, admission, controller start or real probe on PC."""
from pathlib import Path
import sys,ast,hashlib,base64,json,time
D=Path(__file__).resolve().parent
F=D.parents[4]/'cl1330_keyan10/ndp/s5_final'
A='E9-S5-125705-a01'
ROOT='/home/thsxw/cl1330_ndp_s5_'+A
P='675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'
O='d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b'
R='feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3'
Q='e18d37ba6302513d965dadc1562b0d538f946bd60355854ba92f229acc4b1757'
C='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
H=3600*10**9
G=2**30
def need(x):
    if not x:raise ValueError('S5 package or grant conflict')
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    raw=p.read_bytes()
    need(sha(raw)==h)
    return raw
def preflight():
    need(sys.dont_write_bytecode and sys.flags.isolated)
    for p,h in [(F.parent/'DELEGATED_S5_EXECUTE.txt',O),(F.parent/'START_S5.md',R),
                (F/'receipt_pc.py',Q),(F/'authority_pc.py','fc64cc26d53ef6416f3e0fea6bc2ec1f014731bb6ec0de8e838da115815250d1')]:
        checked(p,h)
    code=F/'code'
    m=json.loads(checked(code/'FILES.json',P))
    need(len(m)==98 and m['code.json']==C)
    need(set(m)|{'FILES.json'}=={p.relative_to(code).as_posix() for p in code.rglob('*') if p.is_file()})
    for k,v in m.items():checked(code/k,v)
    sys.path.insert(0,str(F))
    import authority_pc as issuer
    need(issuer.pins()==m and issuer.ATTEMPT==A and issuer.BASE==ROOT)
    return issuer

def validate(i,external):
    # A separately delivered SHA is mandatory. Never mint or correct a grant.
    sc=i.sc
    raw=checked(F/A/'grant.json',sc.token(external))
    r=sc.parse(raw)
    s,t=r['scope'],r['ticket']
    proof=checked(F/A/'review.json',sc.token(s['site_review']))
    p=sc.parse(proof)
    need(raw==sc.pack(r)+b'\n' and set(r)=={'root','ticket','scope'} and r['root']==ROOT+'/admin')
    need((p['package'],p['attempt'],p['root'])==(P,A,ROOT))
    for k in ('site_sha','obligations_sha','isolation_sha','unspent_sha','runtime_sha'):sc.token(p[k])
    need(all(p[k] is True for k in ('no_conflict','all_98_match','no_swap','ready_cpu','start_clear')))
    need(p['protected_cores']>=2 and p['disk_bytes']>=2*G and p['inodes']>=100000)
    need(p['after_external_growth']>=22*G and p['boot'])
    start=s['issued_ns']
    end=min(start+576*H,p['priority_until_ns'])
    need(0<p['site_ns']<=start<=time.time_ns()<end-6*H and end>start+10*H)
    resources=dict(boot=p['boot'],priority_until_ns=p['priority_until_ns'],protected_cores=p['protected_cores'],
                   protected_cpus=p['protected_cpus'],idle_margin=2,disk_bytes=2*G,inodes=100000,
                   reservations=i.protected(p['claims']))
    expected=dict(site='S5',scope='E9',host='241',entropy=125705,groups=107,model='NDPNet',
        training='pending_control',mode='integrated',pins=list(i.PINS),resources=resources,
        package_sha256=P,owner_sha256=O,request_sha256=R,receipt_sha256=Q,site_review=sha(proof),issued_ns=start)
    need(sc.pack(s)==sc.pack(expected))
    cpus=p['cpu_set']
    need(1<=len(cpus)<=3 and set(cpus)<=set(p['allowed']))
    context=i.admission.identity(s)
    need(sc.pack(t)==sc.pack(dict(context=context,attempt=A,cpu_set=cpus,parallel=len(cpus),
        eps=1e-6,worker_bytes=20*G,max_p0_ns=4*H,factor_permille=1250,end_ns=end,
        reserve_ns=6*H,cpu_budget_ns=576*H,first_pin=i.site_entry.first_pin(i.code,context))))
    i.site_entry.policy(i.parent.Ticket(**dict(t,cpu_set=tuple(cpus))),resources)
    return raw,dict(EXTERNAL=external,REVIEW=sha(proof),CONTEXT=context,BOOT=p['boot'])

def render(i,bindings,encoded):
    text=checked(D/'remote.py','6dbbba0676c5c1e4a7248581db1432ad2df7c43e1ff9e412d72919ba848de083').decode('utf8')
    parts={n.name:n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef)}
    def section(name):return ast.get_source_segment(text,parts[name])+'\n'
    common=text[:text.index('def install(')]
    const=dict(ATTEMPT=A,OWNER=O,REQUEST=R,PACKAGE=P,READER=C,RECEIPT=Q,
               PY=i.site_entry.PY,PY_SHA=i.site_entry.PY_SHA,**bindings)
    common+=''.join('%s=%r\n'%(k,v) for k,v in const.items())
    common+="ROOT=Path("+repr(ROOT)+")\nCODE=ROOT/'code'\nADMIN=ROOT/'admin'\nGRANT=ROOT/'grant.json'\n"
    # Python -c has no main file for spawn to rerun. Its only worker target is importable lane.work.
    entry=common+"""if __name__=='__main__':
    environment()
    verified(check(GRANT,EXTERNAL))
    sys.path.insert(0,str(CODE))
    import site_entry
    site_entry.run(ROOT,EXTERNAL,PACKAGE)
"""
    watch=common+section('supervise')+"if __name__=='__main__':supervise("+repr(entry)+")\n"
    call=common+section('install')+"if __name__=='__main__':install("+repr(encoded)+","+repr(watch)+")\n"
    read=common+section('observe')+"if __name__=='__main__':observe()\n"
    need(len(watch.encode())<120000 and call.count('site_entry.run(')==1 and 'site_entry.run' not in read)
    for src in (entry,watch,call,read):compile(src,'<static>','exec')
    shell="""set -euo pipefail
umask 077
cd """+ROOT+"""
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 """+i.site_entry.PY+""" -IB -u - <<'ADMIN_ONLY'
"""
    return {k:(shell+v+'ADMIN_ONLY\n').encode('ascii') for k,v in [('accept_once.sh',call),('observe_admin.sh',read)]}

if __name__=='__main__':
    i=preflight()
    if sys.argv[1:]==['--static']:
        # Compile code paths with unresolved names only. No putative authority or emitted commands.
        render(i,{},'')
        print('static OK, owner/request/receipt/98 members verified, no grant read or generated')
    else:
        need(len(sys.argv)==3 and sys.argv[1]=='--receive')
        raw,bindings=validate(i,sys.argv[2])
        commands=render(i,bindings,base64.b64encode(raw).decode('ascii'))
        folder=D/A
        folder.mkdir(exist_ok=False)
        for k,b in commands.items():
            with (folder/k).open('xb') as f:need(f.write(b)==len(b))
            checked(folder/k,sha(b))
            print(k,sha(b))
