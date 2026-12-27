"""Test only. Builds one synthetic host and lets the unchanged 08 chain (launch.sh, caller.py, control.py, reconcile.py,
site139.py, terminal07.py ...) run in it until it stops by itself. python fixture.py ROOT full|small SCENARIO
SCENARIO: gpu ram driver diag stage produce clean"""
import sys,os,json,time,io,subprocess
import posix_on_pc as host
from common import *
import numpy as np
root=Path(sys.argv[1]);mode,scenario=sys.argv[2:4]
R=str(root).replace('\\','/')
H=root/'h';A=root/'vt/thsxw_mtr_womd07_139_20261210';B=root/'vt/thsxw_mtr_womd08_139_20261212'
RUN='MT139-CL1311-08-a01';P7='MT139-CL1311-07-a01'
GPU='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
PINS={}
for line in (M/'order139s08/BINDINGS.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]:
    v=line.split('\t');PINS[v[0][-2:]]=dict(zip('seed run_identity epoch checkpoint_sha256 run_config_sha256 anchors_sha256 entry_sha256 mtr_source_sha256 nms_source_sha256'.split(),v))
# ---- cohort
def shape(k):
    if mode=='small':return (32,4) if k==0 else (32,1) if k<6 else (2+k%6,0)
    return (32,1+k%5) if k%4==0 else (2+k%9,0)
events=32 if mode=='small' else 40
sizes=[1+(nv-1)*(1+L) for nv,L in map(shape,range(events))]
rep=[L>0 for _,L in map(shape,range(events))]
if mode=='full':
    WN,AN,REP=5858,3150786,3247
    left=REP-sum(rep);quiet=WN-events-left
    rest=AN-sum(sizes)-20*quiet;each,more=divmod(rest,left)
    sizes+=[each+(i<more) for i in range(left)]+[20]*quiet;rep+=[True]*left+[False]*quiet
else:WN,AN,REP=32,sum(sizes),sum(rep)
assert len(sizes)==WN and sum(sizes)==AN and sum(rep)==REP
ORDER=sum(nv-1 for nv,_ in map(shape,range(events)))
numbers={} if mode=='full' else {5858:WN,3150786:AN,3247:REP,148468:ORDER,11603:AN,931:sizes[0]}
fix=dict(mode=mode,scenario=scenario,events=events,sizes=sizes,rep=rep,windows=WN,actions=AN,gpu=GPU,order=ORDER,
    env=dict(CUDA_DEVICE_ORDER='PCI_BUS_ID'),
    registered={'intention_A.pkl':PINS['08']['anchors_sha256'],'trial_eval.py':PINS['08']['entry_sha256'],
        'mtr_source':PINS['08']['mtr_source_sha256'],'nms_source':PINS['08']['nms_source_sha256'],
        'epoch=040-bc707b8aed7014791.ckpt.replica':PINS['07']['checkpoint_sha256'],
        'epoch=040-bc75ecbce4eb34e50.ckpt.replica':PINS['08']['checkpoint_sha256']})
# ---- host
good=dict(uuid=GPU,driver='580.105.08',free=40000,util=0,apps=[],blocks=100000)
bad=dict(gpu=dict(good,free=20000),ram=good,driver=dict(good,driver='999.1')).get(scenario,good)
write(root/'host.json',enc(good));fix['after']=dict(host=bad,ram_kb=9000000 if scenario=='ram' else 100000000)
write(root/'proc/meminfo',b'MemTotal: 200000000 kB\nMemAvailable: 100000000 kB\n')
write(root/'proc/self/cgroup',b'0::/\n');(root/'cg').mkdir()
(root/'wd/thsxw').mkdir(parents=True)
unused=f"""#!/bin/bash
export SYSTEMROOT='C:\\Windows' WALK_ROOT='{R}' PYTHONNODEBUGRANGES=1
case "$1" in
 -I*) shift; exec "$WALK_PY" -IB -X no_debug_ranges '{str(W).replace(chr(92),"/")}/run_isolated.py' "$@" ;;
 *) export PYTHONPATH='{str(W).replace(chr(92),"/")}/site'; exec "$WALK_PY" "$@" ;;
esac
""".encode()
# The same interpreter: a copy of the binary, its library folder reached through a link and never written.
write(A/'runtime/bin/python3.10',Path(REAL_RUNTIME+'/bin/python3.10').read_bytes());os.chmod(A/'runtime/bin/python3.10',0o700)
os.symlink('python3.10',A/'runtime/bin/python');os.symlink(REAL_RUNTIME+'/lib',A/'runtime/lib')
B.mkdir(parents=True);os.symlink(str(A),str(B/'s07'))
write(root/'bin/nvidia-smi',('#!/usr/bin/python3 -IB\n'+(W/'linux/smi.py').read_text()).encode());os.chmod(root/'bin/nvidia-smi',0o700)
code=A/'shared/code';work=code/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
physical={}
def program(p,b):physical[p.name]=write(p,b)
program(code/'derived/womd_throughput_gpu0.py',(W/'fakeb.py').read_bytes())
write(code/'derived/fix.json',enc(fix))
for n in ('entry.py','editor.py','mtr_adapter.py'):program(work/n,b'# synthetic '+n.encode()+b'\n')
program(B/'s08_parts.py',b'# synthetic parts\n')
def production(s,run,extra):
    c=PINS[s]
    return f"""from pathlib import Path
import womd_throughput_gpu0 as b
{extra}RUNTIME=Path('{str(run).replace(chr(92),'/')}');S07=Path('{str(A).replace(chr(92),'/')}')
CKPT_SHA='{c['checkpoint_sha256']}';RUN_SHA='{c['run_config_sha256']}'
b.SEED={c['seed']};b.RUN_IDENTITY='{c['run_identity']}'
""".encode()
program(A/'production_s07.py',production('07',A,''));program(B/'production_s08.py',production('08',B,'import s08_parts as parts\n'))
for run,n in ((A,'epoch=040-bc707b8aed7014791.ckpt.replica'),(B,'epoch=040-bc75ecbce4eb34e50.ckpt.replica')):
    write(run/(n+'.tensor_digests.json'),enc(dict(identity='synthetic')))
write(root/'usr/lib/x86_64-linux-gnu/libnss_sss.so.2',b'synthetic nss library\n')
# ---- inputs
g=np.random.Generator(np.random.PCG64(7));items=[];chosen=[]
for k in range(events):
    nv,L=shape(k);ids=[f'w{k}o{j}' for j in range(nv)];cand=[f'w{k}c{j}' for j in range(L)]
    def block(m,live):
        mask=np.zeros((m,11),bool);mask[:live]=True
        a=dict(obj_trajs=g.normal(size=(m,11,10)).astype('<f4'),obj_trajs_mask=mask,obj_trajs_pos=g.normal(size=(m,11,3)).astype('<f4'),obj_trajs_last_pos=g.normal(size=(m,3)).astype('<f4'))
        for f in a:
            if f!='obj_trajs_mask':a[f][live:]=0
        return a
    x={'s0_'+f:v for f,v in block(32,nv).items()};x.update({'cand_'+f:v for f,v in block(max(L,1),L or 1).items()})
    if L==0:x={f:(v[:0] if f.startswith('cand_') else v) for f,v in x.items()}
    x.update(w_center_objects_world=g.normal(size=10).astype('<f4'),w_map_center=g.normal(size=3).astype('<f4'),w_track_index_to_predict=np.array(k,dtype='<i8'))
    buf=io.BytesIO();np.savez(buf,**x);h=write(A/f'full_inputs/x/{k:04}.npz',buf.getvalue())
    meta=dict(window_id=f'window-{k:04}',target_id=ids[0],slot_ids=ids+[None]*(32-nv),cand_ids=cand,noise_window_index=k)
    n=sizes[k];items.append(dict(meta=meta,file=f'x/{k:04}.npz',sha256=h))
    chosen.append(dict(window_id=meta['window_id'],npz_sha256=h,n_actions=n,formal_batches=[128]*(n//128)+([n%128] if n%128 else [])))
DATA=write(A/'full_inputs/INPUT.json',enc(dict(windows=items,producer='synthetic')))
SEL=write(A/'full_inputs/SELECTION.json',enc(dict(windows=chosen)))
# ---- env.sha256 with as many entries as the real one, on synthetic names
env=''.join(('%064x'%i)+f'  {R}/vt/thsxw_mtr_womd07_139_20261210/runtime/lib/{i}\n' for i in range(20728))
env+='f'*64+f'  {R}/vt/thsxw_mtr_womd08_139_20261212/config\n'
rows=[l.split('  ') for l in env.splitlines()]
ENVPIN={f:h for h,f in rows};fix['build']={'08':sha(enc(ENVPIN)),'07':sha(enc({f:h for f,h in ENVPIN.items() if 'womd07' in f}))}
digests={'a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034':sha(env.encode()),
    'a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390':DATA,'630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e':SEL,
    'f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2':physical['womd_throughput_gpu0.py'],
    '3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe':physical['entry.py'],
    '048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259':physical['editor.py'],
    '34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5':physical['mtr_adapter.py'],
    '75411eec6de669b5282a5db2f2a150a8b995459bb00e21e640c40c774c010e21':physical['s08_parts.py'],
    '102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0':physical['production_s07.py'],
    '87bd678a70908c7746c4c765e61e425669dc51e99ba075635aa6b8dc96717c60':physical['production_s08.py'],
    '0ab58848a249233787ff270ad777621abce33faf2b7c3847c4b11a654f4dc3ea':sha(b'synthetic nss library\n'),
    }
# ---- the 07 records that 08 depends on
def j(p,x):return write(p,enc(x))
O,V,X,S7,JOB,BASE=H/P7,H/(P7+'.CL1324'),H/(P7+'.CL1330'),H/(P7+'.CL1330_07B'),H/'MT_CL1330_07B',H/(P7+'.CL1330_08')
sys.path.insert(0,str(W));import ledgers
real07=dict(HOLD='297caca2f9d65eca6bf97e36f2e9377b73e65f02628e1312da4e8f80f271d80b',
    failed='19783fabdb64e8374c99b43d728c49aa158df6d6aee86059e6d96b8d212f82f6',START='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf',
    formal='854c66e9de4145374dd93d775f4b46958e61619c661caf2a3edafa61a8c1e3c5',release='c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d')
digests[real07['HOLD']]=j(O/'HOLD',dict(category='ValueError',parent=1))
write(O/'EXIT',b'1\n')
digests[real07['failed']]=j(O/'certificate_produce.exit',dict(rc=1))
digests[real07['START']]=j(O/'START.json',dict(synthetic=7));digests[real07['formal']]=j(O/'formal.json',dict(synthetic='formal07'));digests[real07['release']]=j(O/'release.json',dict(synthetic='release07'))
digests['d19ad556e7186c3d92715e74207e3aeffec5bdf3694fcb85a1e342e0040a425d']=j(V/'reserved/transfer',dict(synthetic='transfer'))
digests['0564fd5f62777a5acf9995afee98abae83588e06a5d4dbbdd8934d88fe4e69bf']=j(V/'reserved/HOLD',dict(synthetic='hold'))
digests['bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf']=j(X/'START',dict(synthetic='07 try'))
digests['c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157']=j(X/'HOLD',dict(synthetic='07 hold'))
assert sha(b'1\n')=='4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'
write(H/'MT_CL1330_07/EXIT',b'1\n')
AUTH=j(S7/'START',dict(synthetic='07B ticket'));j(JOB/'authority.json',dict(synthetic='07B ticket'));write(JOB/'EXIT',b'0\n')
digests['a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e']=AUTH
fp={}
if mode=='small':
    host.sys.executable=str(A/'runtime/bin/python')
    fp,F07=ledgers.certificate07(root,A,O/'cold/certificate',fix,DATA,SEL)
    digests['b7ff3ed8c5df54e0e9172196a8f8ebcd4b86e2b50f34211b7c4e0b6ae0d0857a']=F07
zero=[AN,0.0,0,0]
sup=dict(attempt='07B',run=P7,authority=AUTH,previous={'START':digests['bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf'],
        'HOLD':digests['c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157'],'EXIT':sha(b'1\n')},release=False,C_end='UNKNOWN',C_exit=1,
    original_start=digests[real07['START']],formal=digests[real07['formal']],failed_exit=digests[real07['failed']],hold=digests[real07['HOLD']],
    private_sha='1'*64,ordered_sha='2'*64,fingerprints=j(S7/'fingerprints',fp),masks=[0]*7,
    summary=dict(windows=WN,actions=AN,winner=zero,ordered=zero,all64=zero,winner_changes=0,order_changes=0,set_changes=0),
    census=dict(windows=WN,actions=AN,hold_N4=False,outside_unique_max=0,S0_replaceable_outside=0,counts=dict(all=[AN]+[0]*13)))
PRIOR=j(S7/'SUPPLEMENT',sup);digests['654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46']=PRIOR
write(JOB/'receipt',b'SEALED 07B '+PRIOR.encode()+b'\n')
digests['aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2']=write(BASE/'owner08',b'synthetic ruling\n')
digests['bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb']=write(BASE/'request08',b'synthetic request\n')
# ---- the deployed 08 package
lines={'site139.py':[("def verify_build(s):\n    root=A if s=='07' else B\n","def verify_build(s):\n    return '"+fix['build']['08']+"';root=A if s=='07' else B\n"),
        ("def admit(s):\n    top=base(s)\n","def admit(s):\n    top=base(s);disk=lambda *a:10**12;validate_wd=lambda:10**12\n")],
    'evidence.py':[("def mapped_libraries():\n    # Hash each mapped","def mapped_libraries():\n    return "+repr(ledgers.LIBS(root))+" # Hash each mapped")]}
sub=Sub(root,digests,numbers,lines)
names=[l.split('  ')[1] for l in (M/'link08prod/overlay/PACKAGE.sha256').read_text().splitlines()]
files={}
for n in names:
    src=M/'link08prod/overlay'/n
    data=(src if src.exists() else E/'cl1311_mtr139_r2'/n).read_bytes()
    if n=='env.sha256':files[n]=env.encode()
    elif n=='worker.py':files[n]=b'import sys;sys.path.insert(1,'+repr(str(W)).encode()+b')\n'+(W/'worker08c.py').read_bytes()
    elif n.endswith(('.py','.sh')):files[n]=sub(n,data,n.endswith('.sh'))
    else:files[n]=data
top=H/RUN
for n,b in files.items():write(top/'code'/n,b)
PACKAGE=write(top/'code/PACKAGE.sha256',listing(files))
write(root/'fix.json',enc(fix));write(W/'records'/(root.name+'_substitutions_chain.txt'),'\n'.join(n+'\t'+json.dumps(d) for n,d in sub.log).encode(),False)
# ---- release and reservation, made the way terminal07.released reads them
sys.path.insert(0,str(top/'code'));import terminal07
record=terminal07.verify(PRIOR);review=record['review']
chain='c'*64;name08=RUN
facts=dict(chain=chain,common='UNRESOLVED',prior_closed=PRIOR,run=name08,science06='NOT_ACCEPTED')
verdict=dict(chain=chain,decision='PASS',runs=[P7,name08])
RES=BASE/'reserved';delta='d'*64
transfer=j(RES/'transfer',dict(delta=delta))
rel=dict(run=name08,owner='102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae',request='31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994',
    package=PACKAGE,authority='CL1330_RISK_ACCEPTED_PRODUCTION_ONLY',review='PASS',review_sha='a'*64,claims_sha='b'*64,chain=chain,exception=review,
    scientific_release=False,common_stop=False,science06='NOT_ACCEPTED',verdict=verdict,facts=facts,prior_closed=PRIOR,verdict_sha=sha(enc(verdict)),
    common_record=sha(enc(facts)),delta=delta,authorization08=transfer)
msg=j(RES/'challenge',dict(review=sha(enc(record)),closed=PRIOR,next_run=name08,run=P7,package08=PACKAGE,delta=delta,exception=review))
s7=dict(challenge=msg,run=P7,review=sha(enc(record)),closed=PRIOR,science07='NOT_ACCEPTED')
cm=dict(challenge=msg,run=name08,common='UNRESOLVED',science_sha=sha(enc(s7)),facts_sha=sha(enc(facts)))
now=time.time_ns()
rs=dict(resource='RESERVED_08',challenge=msg,common_sha=sha(enc(cm)),run=name08,schedule=dict(from_ns=now-10**12,expires_ns=now+10**15,duration_ns=10**12,
    host_bytes=24*2**30,mode='shared',exclusive=False,cpu_io_ok=True,priority_clear=True,peak_mib=6718,margin_mib=17858))
received=dict(science07=s7,common=cm,facts06=facts,resource=rs);pins={k:sha(enc(v)) for k,v in received.items()}
j(RES/'approval.pins',pins);j(RES/'received',received)
ISSUE=j(RES/'issue08.once',dict(site=dict(resource_sha=pins['resource']),request=dict(release=sha(enc(rel)))))
REL=j(top/'release.json',rel);j(BASE/'journal/release08.json',rel)
outside=foreign(root)
assert not outside,outside[:4]
began=time.time()
p=host.real['Popen']([BASH,'--noprofile','--norc',posix(top/'code/launch.sh'),'08',PACKAGE,REL],cwd=str(top),stdin=subprocess.DEVNULL)
p.wait()
digests.update({'420fcf5c676b9a23cabc12ef25c2a980b8e1d0509a1f025d186d9952b7658e92':PACKAGE,'1f340a2439735e9e20aeab8c2b31e211f93349a957fd9cdefda49bf7892d4699':REL,
    '8cf7b14a80564bf96f09443c68cb69ee30629acb707691d7be18f4d6edc3d463':ISSUE,'4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27':sha((top/'START.json').read_bytes()),
    '0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439':sha((top/'formal.json').read_bytes()),
    '00291c7ae09c1d60bcb75ce437beae851c48ae293fc8e6ba1a9399978baa36ea':json.loads((top/'formal.json').read_bytes())['pins']['RUN_IDENTITY.json']})
for n in ('site139.py','pair139.py','evidence.py','metrics.py','placement.py','reconcile.py','downstream.py','construct.py','receipt.py','terminal07.py'):
    digests[sha(((M/'link08prod/overlay'/n) if (M/'link08prod/overlay'/n).exists() else E/'cl1311_mtr139_r2'/n).read_bytes())]=sha(files[n])
numbers.update({4021607:json.loads((top/'PARENT').read_bytes()),3217429:json.loads((top/'certificate_produce.pid').read_bytes())})
write(root/'subst.json',json.dumps(dict(digests=digests,numbers=list(numbers.items()),lines=lines)).encode())
hold=(top/'HOLD').read_bytes().decode().strip() if (top/'HOLD').exists() else None
print(json.dumps(dict(root=root.name,mode=mode,scenario=scenario,launch_rc=p.returncode,EXIT=(top/'EXIT').read_text().strip(),HOLD=hold,closed=(top/'CLOSED.json').exists(),
    last=(top/'parent.log').read_text().splitlines()[-1][:120],seconds=round(time.time()-began,1))))
