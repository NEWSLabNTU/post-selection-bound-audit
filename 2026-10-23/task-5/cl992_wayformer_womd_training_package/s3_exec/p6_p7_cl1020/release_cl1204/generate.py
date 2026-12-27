"""One manual PC invocation by the relay owner after DONE. No SSH or launch."""
import sys, json, subprocess, tarfile, hashlib, io, re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import R,D,C,T,SITE,inputs,put,h
if not __debug__: raise RuntimeError('Do not disable assertions')
assert h(R/'inputs.json')=='6fda5e12674c7bab61b5ae4b714bcfa865884c416706109f64c71f36fe0ebf7b'
def equal(x,y):
    print('observed',x,'expected',y,flush=True)
    assert x==y
for p,v in json.loads((R/'inputs.json').read_bytes()).items():
    print(p)
    equal(h(T/p),v)
M,G,s=inputs()
W=D/'records/wait_p6_s08'
O=D/'p6_s08'
man=O/'MANIFEST.json'
land=O/'LANDING_RECEIPT.json'
end=(W/'events.log').read_text().splitlines()[-1].split()
equal(end[1:2],['DONE'])
equal(end[-1],h(land))
line=(W/'terminal.txt').read_bytes()
assert line.startswith(b'P1_TERMINAL_CKPT_VERIFIED ')
p=json.loads(line.split(b' ',1)[1])
equal((p['run'],p['epoch']),('f41ce3af9768476eb73998c11e868ab3',150))
base='/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/'
equal(p['receipt'],base+'runs/'+p['run']+'/run_end_record.json')
equal(p['checkpoint'],base+'checkpoints/epoch=150-bf41ce3af9768476e.ckpt')
m=json.loads(man.read_bytes())
r=json.loads(land.read_bytes())
equal(m['seed'],20261008)
equal((r['label'],r['status'],r['manifest_sha256'],r['tar_sha256']),('s08','pass',h(man),h(O/'transfer.tar')))
equal(m['files'][0],dict(name='checkpoint/'+Path(p['checkpoint']).name,source=p['checkpoint'],bytes=p['bytes'],sha256=p['sha256']))
equal([a['sha256'] for a in m['files'][1:3]],[h(D.parent/'seed08_prep_20261211/set'/Path(x['name']).name) for x in m['files'][1:3]])
with tarfile.open(O/'transfer.tar') as tar:
    members=tar.getmembers()
    equal(len(members),len(m['files']))
    equal(len(r['files']),len(members))
    for a,b,f in zip(m['files'],r['files'],members):
        equal((f.name,hashlib.sha256(tar.extractfile(f).read()).hexdigest()),(a['name'],a['sha256']))
        equal(b,dict(name=a['name'],sha256=a['sha256'],bytes=f.size))
out=R/'final'
out.mkdir()
main,later,arm=[out/k for k in ('main','later','rearm')]
rec=D/'records/cl1204_final'
rec.mkdir()
def run(*args):
    cmd=[sys.executable,'-I','-B','-X','utf8',*map(str,args)]
    print(subprocess.list2cmdline(cmd),flush=True)
    subprocess.run(cmd,check=True)
tools=C/'cl1162_home'
run(tools/'make_main_first.py','seed',main,'08',man,SITE)
run(tools/'make_cl1058.py','later',later,'08',man,'waiter_s07_later',SITE)
for name,b in G.build('08',s,dict(G.MORE),None).items():
    put(arm/name,b)
    equal(h(arm/name),h(R/'independent'/name))
for name,pkg in [('check_m6',main),('check_z',later)]:
    run(R/'checks'/(name+'.py'),pkg,man,'08',rec/name)
cmp=R/'checks/compare_packed.py'
run(cmp,'main',main/'step_2_start_241.sh',main/'step_1_pause_241.sh',main/'step_3_resume_241.sh')
run(cmp,'later',later/'step_later_241.sh')
deps=(R/'dependencies.tsv').read_text().splitlines()
def dep(source,digest,target):
    deps.append('241\t%s\t%s\t%s\tPENDING\tPENDING'%(source,digest,target))
for row in m['files']: dep(man,row['sha256'],s['p6']+'/s08/files/'+row['name'])
for f in (man,land): dep(f,h(f),s['p6']+'/s08/'+f.name)
dep(main/'PREFLIGHT_PARAMS_S08.json',h(main/'PREFLIGHT_PARAMS_S08.json'),s['p7']+'/preflight_s08.json')
for sh in sorted(out.glob('*/step_*.sh')):
    raw=sh.read_bytes()
    (packed,)=re.findall(rb"fromhex\('([0-9a-f]+)'\)",raw)
    (target,)=re.findall(rb"extractall\('([^']+)'\)",raw)
    with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(packed.decode()))) as tar:
        for f in tar.getmembers():
            dep(str(sh)+'#'+f.name,hashlib.sha256(tar.extractfile(f).read()).hexdigest(),target.decode()+'/'+f.name)
put(out/'dependencies.tsv',('\n'.join(deps)+'\n').encode())
paths=[p for p in sorted(out.rglob('*')) if p.is_file()]
put(out/'SHA256SUMS.txt',''.join('%s  %s\n'%(h(p),p) for p in paths).encode())
print('PC_PACKAGE_READY',len(paths))
