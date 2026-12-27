"""PC preparation, existing logged channel only. No signing, no network, no automatic launch."""
from pathlib import Path
import sys,os,ast,time,base64,json,argparse
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import custody
from custody import need,checked,sha,parse,pack,token,inventory,delta
F=D.parents[4]/'cl1330_keyan10/ndp/s5_staged'
A='E9-S5-125705-a01-r3'
ROOT='/home/thsxw/cl1330_ndp_s5_'+A
O='d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b'
R='feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3'
C=custody.READER
P='62b8c22ae5ab4e729c4d6a646cc5e9dfac7a2a595bec67c257ff90262e1877e8'
ISSUER='4435eeb08fd1a0075214adcbde074d460d73d6330ee81bf72e85018a0edd2b1e'
Q='36d0db4e09be59f335e7a72aa1c1a0196109c93eafcc2b27fc326f71d060346f'
CHANGE='b9ba8b2c316c4433b28951b2be5aefe6c54cce1db8e5c41472fa72cbc2d5d610'
RESOURCE='d2f3950250a3ba5896dc42a17553b5af52163f02986f143c4eae61d12022367b'
H,G=3600*10**9,2**30
def preflight(package,authority):
    need(sys.flags.isolated and sys.dont_write_bytecode)
    need(package==P and authority==ISSUER)
    checked(F.parent/'DELEGATED_S5_EXECUTE.txt',O)
    checked(F.parent/'START_S5.md',R)
    checked(F/'authority_pc.py',token(authority))
    checked(F/'staged.diff',CHANGE)
    checked(F.parent/'DELEGATED_S5_TRANSITION.txt','dd8534b4b85ae68ab4fa60bc074f464eed97d2a3a46b2de0d623609c3ac26c1c')
    checked(F/'receipt_pc.py',Q)
    old=inventory(F.parent/'s5_transition/code',custody.ORIGINAL)
    new=inventory(F/'code',token(package))
    delta(old,new)
    need(new['site_resources.py']==RESOURCE and new['parent.py']=='d344cf1e5d714c8c168c4eff6bc461b146366c28755ad94b626113f06e97ddb8')
    for k in ('lane.py','bridge.py'):checked(D.parent/k,new[k])
    sys.path.insert(0,str(F))
    import authority_pc as i,site_resources,site_entry
    need(i.PACKAGE==package and i.ATTEMPT==A and i.BASE==ROOT and i.OWNER==O and i.REQUEST==R)
    need(i.RECEIPT==Q and i.pins()==new and i.DELTA==F.parent/'DELEGATED_S5_STAGED.txt')
    need(i.code.resolve()==F/'code' and i.parent.P0_ESTIMATE==12*G)
    need(i.ready(dict(after_external_growth=14*G)) and not i.ready(dict(after_external_growth=14*G-1)))
    for m in (site_resources,site_entry,i.parent,i.admission):
        need(Path(m.__file__).resolve().parent==F/'code')
    need(callable(site_resources.validate_live) and callable(site_resources.validate_release))
    need(i.sc.inventory(F/'code',package,i.PINS)==new)
    return i

def validate(i,external,delta_pin,*,launch):
    P,Q=i.PACKAGE,i.RECEIPT
    # A separately delivered SHA is mandatory. Never mint or correct a grant.
    sc=i.sc
    raw=checked(F/A/'grant.json',sc.token(external))
    r=sc.parse(raw)
    s,t=r['scope'],r['ticket']
    proof=checked(F/A/'review.json',sc.token(s['site_review']))
    p=sc.parse(proof)
    need(proof==sc.pack(p)+b'\n' and p['delta_sha256']==delta_pin)
    need(raw==sc.pack(r)+b'\n' and set(r)=={'root','ticket','scope'} and r['root']==ROOT+'/admin')
    need((p['package'],p['attempt'],p['root'])==(P,A,ROOT))
    for k in ('site_sha','obligations_sha','isolation_sha','unspent_sha','runtime_sha'):sc.token(p[k])
    need(all(p[k] is True for k in ('no_conflict','all_98_match','no_swap','ready_cpu','start_clear')))
    need(p['protected_cores']>=2 and p['disk_bytes']>=2*G and p['inodes']>=100000)
    need(i.ready(p) and p['boot'])
    start=s['issued_ns']
    end=min(start+576*H,p['priority_until_ns'])
    need(0<p['site_ns']<=start<=time.time_ns()<end and end>start+10*H)
    if launch:need(time.time_ns()<end-6*H)
    resources=dict(boot=p['boot'],priority_until_ns=p['priority_until_ns'],protected_cores=p['protected_cores'],
                   protected_cpus=p['protected_cpus'],idle_margin=2,disk_bytes=2*G,inodes=100000,
                   reservations=i.protected(p['claims'],p['release_pins']))
    expected=dict(site='S5',scope='E9',host='241',entropy=125705,groups=107,model='NDPNet',
        training='pending_control',mode='integrated',pins=list(i.PINS),resources=resources,
        package_sha256=P,owner_sha256=O,request_sha256=R,delta_sha256=delta_pin,receipt_sha256=Q,site_review=sha(proof),issued_ns=start)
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
    P,Q=i.PACKAGE,i.RECEIPT
    text=checked(D.parents[1]/'site_final_pc/receive_241/remote.py','6dbbba0676c5c1e4a7248581db1432ad2df7c43e1ff9e412d72919ba848de083').decode('utf8')
    parts={n.name:n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef)}
    def section(name):return ast.get_source_segment(text,parts[name])+'\n'
    common=text[:text.index('def install(')]
    const=dict(ATTEMPT=A,OWNER=O,REQUEST=R,PACKAGE=P,READER=C,RECEIPT=Q,
               PY=i.site_entry.PY,PY_SHA=i.site_entry.PY_SHA,**bindings)
    common=common.replace("need(a['receipt_sha256']", "need(a['delta_sha256']==DELTA)\n    need(a['receipt_sha256']")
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
    old_check="    old=Path("+repr(custody.OLDROOT)+")\n    need(old.resolve(strict=True)==old and {p.name for p in old.iterdir()}=={'code','admin','restricted'})\n    need(not any((old/'admin').iterdir()) and not any((old/'restricted').iterdir()))\n"
    old_check+=old_check.replace(custody.OLDROOT,custody.LEGACY)
    install=section('install').replace('    raw=base64.b64decode',old_check+'    raw=base64.b64decode')
    need(old_check in install)
    call=common+install+"if __name__=='__main__':install("+repr(encoded)+","+repr(watch)+")\n"
    observe=section('observe').replace("select(snap,","select(snap,'returns',").replace("if not outer:\n        samples=","if outer or not stop:\n        samples=")
    need("select(snap,'returns'," in observe)
    read=common+observe+"if __name__=='__main__':observe()\n"
    need(len(watch.encode())<120000 and call.count('site_entry.run(')==1 and 'site_entry.run' not in read)
    for src in (entry,watch,call,read):compile(src,'<static>','exec')
    shell="""set -euo pipefail
umask 077
cd """+ROOT+"""
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 """+i.site_entry.PY+""" -IB -u - <<'ADMIN_ONLY'
"""
    return {k:(shell+v+'ADMIN_ONLY\n').encode('ascii') for k,v in [('accept_once.sh',call),('observe_admin.sh',read)]}


def enc(b):return base64.b64encode(b).decode('ascii')
def shell(i,action,bindings):
    # No external input on the host except the one embedded, pre-pinned document.
    common=(D/'custody.py').read_text('utf8')
    source=common+'\nimport base64,socket\n'
    source+="need(os.getuid()==1000090 and socket.gethostname()=='newslab-server-241')\n"
    source+="need(sys.executable=="+repr(i.site_entry.PY)+" and sha(Path(sys.executable).read_bytes())=="+repr(i.site_entry.PY_SHA)+")\n"
    source+="root=Path("+repr(ROOT)+")\n"
    source+="package="+repr(i.PACKAGE)+"\n"
    if action=='deploy':
        manifest=checked(i.code/'FILES.json',i.PACKAGE)
        modules={k:enc(checked(i.code/k,parse(manifest)[k])) for k in custody.CHANGED}
        source+="deploy(root,base64.b64decode("+repr(enc(manifest))+"),package,{k:base64.b64decode(v) for k,v in "+repr(modules)+".items()})\n"
        source+="print('verified',root,package,98,'before grant')\n"
    else:
        source+=(D/'deliver.py').read_text('utf8')+'\n'
        source+="need(root.resolve(strict=True)==root)\n"
        source+="inventory(root/'code',package)\nsys.path.insert(0,str(root/'code'))\n"
        source+="try:\n    place(root,"+repr(bindings['role'])+",base64.b64decode("+repr(enc(bindings['raw']))+"),"+repr(bindings['pin'])+","+repr(bindings['grant'])+",package,"+repr(bindings['is_live'])+")\n"
        source+="except BaseException:\n    raise SystemExit('handover not confirmed') from None\n"
    compile(source,'<administrative>','exec')
    return ("""set -euo pipefail
umask 077
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 """+i.site_entry.PY+""" -IB -u - <<'ADMIN_ONLY'
"""+source+'ADMIN_ONLY\n').encode()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['static','deploy','receive','release','live'])
    parser.add_argument('--delta')
    parser.add_argument('--grant')
    parser.add_argument('--role',choices=('K6','a02','T1'))
    parser.add_argument('--document')
    x=parser.parse_args()
    i=preflight(P,ISSUER)
    if x.mode=='static':
        need(not any((x.delta,x.grant,x.role,x.document)))
        render(i,{},'')
        shell(i,'deploy',{})
        shell(i,'release',dict(role='T1',pin=None,raw=b'',grant=None,is_live=False))
        print('No ticket or commands emitted. Static only.',A,i.PACKAGE)
        return
    checked(i.DELTA,token(x.delta))
    need(not os.path.lexists(i.LEGACY) and not os.path.lexists(i.TRANSITION))
    if x.mode=='deploy':
        need(not any((x.grant,x.role,x.document)))
        outputs={'deploy_new.sh':shell(i,'deploy',{})}
    else:
        raw,binding=validate(i,token(x.grant),x.delta,launch=x.mode=='receive')
        if x.mode=='receive':
            need(not x.role and not x.document)
            outputs=render(i,dict(binding,DELTA=x.delta),enc(raw))
        else:
            live=x.mode=='live'
            role=x.role
            token(x.document)
            import deliver
            name=deliver.role_file(role,live)
            b=checked(F/A/name,x.document)
            deliver.verify_one(b,x.document,role,parse(raw),x.grant,time.time_ns(),live)
            outputs={name[:-5]+'.sh':shell(i,x.mode,dict(role=role,pin=x.document,raw=b,grant=x.grant,is_live=live))}
    target=D/A
    target.mkdir(mode=0o700,exist_ok=True)
    for name,payload in outputs.items():
        custody.write_once(target/name,payload)
        print(name,len(payload),sha(payload))

if __name__=='__main__':main()
