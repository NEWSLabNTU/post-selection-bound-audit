"""Taipei 2026-12-22. Offline, from T5. Restricted to named handoffs, summaries and synthetic cases. No experiment entry calls."""
import json,re,hashlib,csv,collections
from pathlib import Path as P
t=P.cwd()
k=t/'cl1330_keyan10'
dp=t/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
dn=k/'ndp/s5_staged'
b=t/'cl_mainline_five_models_20261222'
w=k/'wf/approval22'
e=t/'cl829_mtr_formal_training_entry/exec'
ma=e/'cl1330_nuplan_pc_20261222'
ml=e/'cl1330_mt/link08prod'
n=t/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc'
op=t/'cl_mainline_operations_20261222'
sa=t/'cl131_post_seed2_tools/phase_b/ssh_log'
j=dp/'join30'
def txt(p):return p.read_text('utf-8-sig')
def js(p):return json.loads(txt(p))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def getrefs():
 p=b/'MAINLINE_BOARD_FIVE_20261222.md'
 assert h(p)=='ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4'
 r={}
 for s in txt(p).splitlines():
  if re.match(r'^C\d+ \| sha ',s):
   i,_,name,x=s.split(' | ')
   assert name[:3]=='T5\\' and i not in r
   f=t/name[3:]
   assert h(f)==x,(i,name)
   r[i]=f
 assert len(r)==77,len(r)
 return r
refs=getrefs()
import subprocess,sys
for nm in ['compare','eligible','topups']:
 r=subprocess.run([sys.executable,'-IB','-X','utf8',str(b/(nm+'.py'))],cwd=t,capture_output=True)
 assert r.returncode==0,(nm,r.stderr[-280:])
 y=b/(nm.upper()+'.txt')
 assert r.stdout.decode('utf-8-sig').splitlines()==txt(y).splitlines(),nm
 assert r.stdout.replace(b'\r\n',b'\n')==y.read_bytes().replace(b'\r\n',b'\n')
 print(nm,len(txt(y).splitlines()),'lines, identical after CRLF to LF')


aw=js(refs['C43'])
an=js(refs['C12'])
ww=json.loads(txt(refs['C199']).splitlines()[2].split(' ',3)[-1])

import statistics,math
print('board v4 direct pins',len(refs))
ss=['20261006','20261007','20261008']
seeds=list(map(int,ss))
codes=['W4','W2','W1']
def check(x,y):
 assert math.isclose(x,y,rel_tol=0,abs_tol=1.e-8),(x,y)
def validate_series(label,columns,outputs,delta):
 for i,row in enumerate(columns):
  check(row[0]+row[1],row[2])
 for i,a in enumerate(outputs):
  check(statistics.mean(r[i] for r in columns),a[0]); assert a[1]<a[2]
 check(outputs[0][0]+outputs[1][0],outputs[2][0])
 print(label,'W4 W2 W1',*[round(x[0],7) for x in outputs],'Delta',round(delta,8),'W2 interval',*[round(x,7) for x in outputs[1][1:]])
qb=aw['thresholds'];assert qb['n']==5858 and qb['gates']==dict.fromkeys(ss,True)
check(.01*statistics.mean(qb['E_mean_mm'].values()),qb['delta_W_mm'])
assert aw['W1_eq_W2_plus_W4']['pass']
assert list(ww['gates'])==ss and all(q['pass'] and q['n']==5858 for q in ww['gates'].values())
assert all(sum(x[1])==5858 and x[1][0]==2611 for x in ww['support'])
assert ww['threshold'][0]==seeds
assert len(an['bundles'][0]['signature'])==243
nu=[an['tables'][i] for i in ['N6-C-med','S-N6','S-C-med']]
dnu=nu[1]['average']['interpretation'][1]['reference']
wf=lambda s:{v[4]:v[5:8] for v in ww['core'] if v[3]==s and v[:3]==['WF','F0-36','mm']}
arows=list(csv.reader(txt(refs['C219']).splitlines(),delimiter='\t'))
a6=[[float(next(v[3] for v in arows if v[:3]==['WOMD',s,c])) for c in codes] for s in ss]
ao=[[aw['endpoints'][c]['point'],*aw['endpoints'][c]['A95']] for c in codes]
wo=[wf(seeds)[c] for c in codes]
validate_series('AutoBot/WOMD',a6,ao,qb['delta_W_mm'])
validate_series('Wayformer/WOMD',[[wf([s])[c][0] for c in codes] for s in seeds],wo,ww['threshold'][1])
assert ao[1][1]<0<ao[1][2]<qb['delta_W_mm'] and 0<wo[1][1]<wo[1][2]<ww['threshold'][1]
for axis in ['day','cluster']:
 outs=[[c['average']['point'],c['average'][axis]['low'],c['average'][axis]['high']] for c in nu]
 validate_series('AutoBot/nuPlan '+axis,[[c[s]['point'] for c in nu] for s in ss],outs,dnu)
 assert 0<outs[1][1]<dnu<outs[1][0]<outs[1][2]
print('No new label reads, no recomputation of fitted models or intervals; AB-W seed W4 inputs include derived points.')

def scan_hashes(folder,items,expected):
 assert len(items)==expected
 for name,d in items.items():
  p=folder/name
  assert folder.resolve() in p.resolve().parents and h(p)==d,name
def uniq(rows,kw):
 assert len({rows[s][kw] for s in ss})==3,kw
def admin(no):
 folder=sa/(str(no)+'_10.4.42.241')
 m=js(folder/'meta.json')
 assert m['rc']==0 and h(folder/'stdout.txt')==m['stdout_sha256']
 return txt(folder/'stdout.txt')
tf=k/'t1'; iss=js(tf/'ISSUED_T1_r4.json')
assert h(tf/'ISSUED_T1_r4.json')=='327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e'
for key,mp in [('authorizations',{'owner_exception':'OWNER_EXCEPTION_T1_r4.json','delegated_decision':'DELEGATED_T1_K6_ACCEPTANCE.json'}),('evidence',{'accepted_K6':'ACCEPTED_K6_r4.json','owner':'DECISION_T1_r4.md','provenance':'PROVENANCE_T1_r4.json','request':'REQUEST_r4.md','review':'REVIEW_T1_r4.json'})]:
 for field,path in mp.items(): assert h(tf/path)==iss[key][field],field
ac=js(tf/'ACCEPTED_K6_r4.json')
ck=js(dp/'return03/receipt.json')
assert h(dp/'return03/receipt.json')==ac['projection_sha']
assert ac['K6_groups']==len(ck['passing'])==107 and ck['same'] and all(m==seeds for m in ck['passing'])
assert len(ck['diagnostics'])==8 and all(ck['coverage'].values())
assert ac['certified']==ck['certified']==False and not ck['release'] and sum(ac['diagnostic_flags'].values())==49
assert ac['diagnostic_flags']['empirical screen excursion']==24
tree=js(j/'FILES.json')
outer=js(j/'outer30_r2.json')
scan_hashes(j/'tree',tree,96);scan_hashes(j/'outer30_r2',outer,6)
assert not set(tree)&set(outer)
parts={}
for who,count in [('118',29),('241',101)]:
 fn=j/('outer30_r2_'+who+'.json')
 assert h(fn)==js(tf/'REVIEW_T1_r4.json')['endpoints'][who]
 side=js(fn);assert len(side)==count and side.items()<=(tree|outer).items()
 parts.update(side)
assert parts=={z:q for z,q in (tree|outer).items() if z!='pc24.py'}
assert set(js(j/'outer30_r2_118.json'))=={q for q in parts if q.startswith('bridge/') or q in ('activation24.py','pair24.py','custody24.py','profile13.py','registry_ab.py','binding14.py','pair_admin.py') or q in outer and q!='summary30.py'}
u=js(dp/'prep30_r4/review_bytes.json')
assert h(dp/'prep30_r4/review_bytes.json')==iss['originals']['permit'] and u['tree']==h(j/'FILES.json') and u['bundle']==h(j/'outer30_r2.json')
assert u['model']=='DenseTNT' and u['paper_scope']==iss['scope']=='DenseTNT-T1-internal-primary8-supplement33'
assert u['accepted_K6']==iss['evidence']['accepted_K6'] and u['K6_groups']==107
pr=js(tf/'PROVENANCE_T1_r4.json')
assert pr['train_refs']==u['refs'] and list(pr['bindings']['seeds'])==sorted(u['pairs'])==ss and len(set(u['pairs'].values()))==3
for kw in ['build','readback']:uniq(pr['bindings']['seeds'],kw)
ts=iss['transfer_status']
assert ts['source_exit']==0 and ts['legs']['outer']==[0,0] and ts['legs']['eof'] and all(ts[f] for f in ('bidirectional_counts_match','plans_match','private_header_receipts_match'))
for number,digest in iss['ssh_stdout'].items():
 match=list(sa.glob(number+'_10.*/meta.json'))
 assert len(match)==1 and js(match[0])['stdout_sha256']==digest,number
st=json.loads(admin(10439).split(' ',1)[1])
assert st['attempt']==u['attempt'] and st['detach_sha']==iss['originals']['detach241']
assert st['state']=='active' and [st['done']['closed-'+s] for s in ss]==[True,True,False] and all(st['done']['reserve-'+s] for s in ss)
print('DenseTNT: 107 K6 common membership only, certified=false, flags',sum(ac['diagnostic_flags'].values()),'T1 scope',u['paper_scope'],'96+6, 118/241 29/101, evidence linked',len(iss['ssh_stdout']),'admin 10439 06/07 closed, 08 reserved; not final.')
nd=js(k/'records/numeric_sources_ndp_r2.json')
scan_hashes(t,nd['sources'],30)
fixed={s:nd['per_seed'][s]['fixed'] for s in ss}
for kw in ['checkpoint','original_sha256','payload']:uniq(fixed,kw)
for s in ss:
 d=fixed[s];assert d['build']==d['precision']=='unknown' and not d['paired_environment_resolved'] and not d['producer_record_verified']
 assert all(s in x for x in nd['per_seed'][s]['calibration'])
nc=dn/'code'
scan_hashes(nc,js(nc/'FILES.json'),98)
scan_hashes(nc/'tree',js(nc/'code.json'),63)
ticket=js(dn/'E9-S5-125705-a01-r3/review.json')
assert ticket['package']==h(nc/'FILES.json')=='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
ndentry=js(n/'entry30/PC_INDEX.json');assert ndentry['pc_only']
scan_hashes(t,ndentry['files'],11)
old,oldcpu=map(json.loads,admin(10435).splitlines())
now,cp=map(json.loads,admin(10440).splitlines())
assert len({old['context'],now['context'],cp['context'],oldcpu['context']})==1 and old['grant_sha']==now['grant_sha'] and not now['exits']
assert now['attempt']==ticket['attempt']
for i,row in cp['processes'].items():
 prev=oldcpu['processes'][i]
 assert row['pid']==prev['pid'] and row['tick']==prev['tick'] and row['cpu_ticks']>prev['cpu_ticks']
assert cp['processes']['T1']['pid']==st['pid'] and cp['processes']['T1']['tick']==st['tick']
gp=nc/'retained107/GROUPS_CL1318.tsv'
groups=[]
for line in txt(gp).splitlines()[1:]:
 x,s,jj,a,kk,bb,q,ee=line.split('\t')
 groups.append([int(jj),a,int(kk),int(bb)])
assert len(groups)==107
groups.sort(key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
done=[ [g for g in groups if g[0]==int(i)].index(v['group']) for i,v in sorted(now['latest'].items()) ]
print('NDPNet: 98 files, reader 63, PC-only T1 11, sources 30, 243 build/precision unknown, original 10435 to 10440 CPU advanced, S5 group lower bound',done,sum(done),'no bucket receipt')
mr=js(k/'records/primary30_high_20261222_0704.json')
assert not mr['read_permit'] and not mr['release']
m=mr['seeds'];uniq(m,'checkpoint')
for s,host in zip(ss,['241','139','139']):
 a=m[s];assert str(a['host'])==host and str(a['seed'])==s and a['precision']=='highest' and a['epoch']==40 and a['O']['closed']
 assert bool(a['O_CERT'])==(s==ss[0])
 if host=='139':
  name='order139s'+s[-2:]+'_collect'+s[-2:]+'_handover_'
  assert not a['pair'] and h(ml/(name+'0704.out'))==mr['observations'][name+'0704']['stdout']
  first=ml/(name+('0704' if s==ss[1] else '0358')+'.out')
  assert h(first)==a['receipt'] and all(a['O']['closed'] in txt(f) for f in [first,ml/(name+'0704.out')])
assert m[ss[1]]['original_C_exit']==1 and m[ss[1]]['original_C_end']=='UNKNOWN' and m[ss[1]]['nss']['formal'][0]=='mapped_validated'
assert h(ml/'phaseC08_1118.out')=='862c8951846432eef65ff8c66dbb062b85a5b251260b145bbfe391a83892a590'
print('MTR WOMD:',[(s,m[s]['checkpoint'][:10],m[s]['host'],bool(m[s]['O_CERT'])) for s in ss],'O 3; old 07 C exit 1 end UNKNOWN; read_permit=false')
import zipfile,difflib,ast
wr=t/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
f3=wr/'split/pc22/sources/site241/first22_r3'
f2=f3.with_name('first22_r2')
def maps(p):
 with zipfile.ZipFile(p/'COLD.zip') as z:
  return {v:z.read(v) for v in z.namelist()}
oldm,newm=maps(f2),maps(f3)

from pathlib import PurePosixPath as UP
wf=w/'issue13_r3'
hd=lambda raw:hashlib.sha256(raw).hexdigest()
assert h(wf/'INDEX13.json')=='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
idx=js(wf/'INDEX13.json')
assert h(wf/'SCOPE13.md')==idx['scope_sha256']=='88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031'
assert h(wf/'SOURCES13.tsv')==idx['source_table_sha256']=='cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a'
assert idx['state']=='UNSIGNED' and not any(idx[x] for x in ('truth_join','deploy','permit','signed_at','approved_by'))
catalog=list(csv.DictReader(txt(wf/'SOURCES13.tsv').splitlines(),delimiter='\t'))
assert len(catalog)==len({x['t5_relative'] for x in catalog})==195
for row in catalog:
 assert h(t/row['t5_relative'])==row['sha256']
for num,doc in enumerate(idx['items'],1):
 assert doc['evidence']=={a['t5_relative']:a['sha256'] for a in catalog if str(num) in a['items'].split('+')}
 assert doc['item']==num
assert len(idx['items'])==12
stg=idx['at_signing']
assert stg['formal_only'] and stg['per_window_batch']==128 and stg['tail_inclusive']==[1,128]
assert not any(stg[x] for x in ['certificate_build','certificate_score','certificate_bounds_or_outputs','additional_action_scalar_retention','additional_bands'])
assert set(oldm)==set(newm) and len(newm)==64
assert [k for k in newm if newm[k]!=oldm[k]]==['code/apply_session.py']
assert hd(newm['code/apply_session.py'])=='add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297'
cfg=js(f3/'RECIPE.json')
assert cfg['state']=='UNBOUND' and cfg['models']==None
assert cfg['sources']=={p[5:]:hd(buf) for p,buf in newm.items() if p.startswith('code/')}
assert len(cfg['sources'])==54 and cfg['input_roots']==js(f2/'RECIPE.json')['input_roots']
for fn,buf in newm.items():
 if fn.startswith('code/'):assert hd(buf)==idx['selected_role_map']['241/'+fn],fn
for name,v in cfg['sources'].items():
 ast.parse(newm['code/'+name])
assert cfg['sources']['forward142.py']==idx['selected_role_map']['142/transport-or-forward/forward142.py']
fwd=ast.parse(newm['code/forward142.py'])
locks=next(ast.literal_eval(q.value) for q in fwd.body if isinstance(q,ast.Assign) and any(getattr(r,'id','')=='LOCKS' for r in q.targets))
assert set(locks)==set(seeds)
assert idx['first_receipts']==js(w/'desk22.json')['systems']
assert len({r['checkpoint'] for r in idx['first_receipts']})==3
for s0,row in zip(seeds,idx['first_receipts']):
 assert row['system']==s0 and row['launch_id']==f'wf{s0}_a01' and locks[s0][1]==row['checkpoint'] and row['checkpoint_epoch']==150
 assert row['evidence']=='ACCOUNTED_DECLARATION_ONLY'
for key,binding in cfg.items():
 if not isinstance(binding,dict) or not {'path','sha256'}<=set(binding):continue
 a=UP(binding['path'])
 if UP(cfg['root']) in a.parents:assert hd(newm[str(a.relative_to(cfg['root']))])==binding['sha256']
 else:assert any(UP(d) in a.parents for d in cfg['input_roots']),key
env=js(f3/'environment.json')
for entry in env['runtime_files']:
 assert any(UP(r) in UP(entry['path']).parents for r in cfg['input_roots']),entry['path']
print('WF nuPlan: unsigned 12/195, three 150 identities match forward locks. 64 archive entries, change only apply_session. Runtime locations covered',len(env['runtime_files']),'unbound, no input read.')
for nm,args,prior in [('manifest13',['--verify',h(wf/'INDEX13.json')],None),('check_candidate13',[],'VERIFY13.txt'),('check_join13',[],'JOIN13.txt')]:
 run=subprocess.run([sys.executable,'-IB','-X','utf8',str(wf/(nm+'.py')),*args],capture_output=True,cwd=wf)
 assert run.returncode==0,(nm,run.stderr[-350:])
 if prior:assert run.stdout.decode('utf-8-sig').splitlines()==txt(wf/prior).splitlines(),nm
 print(nm,'OK (PC evidence/synthetic only)')
mt=t/'cl471_wayformer_training/remote/ssh142_log/3258_10.2.15.142'
lines=txt(mt/'stdout.txt').splitlines()

import copy,types
from unittest.mock import patch
assert js(mt/'meta.json')['rc']==0 and js(mt/'meta.json')['stdout_sha256']==h(mt/'stdout.txt')=='d2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04'
aa=ma/'a1_rebind_01'
assert h(aa/'BASIS.sha256')=='dc5a6233276841f49b97b96128aa30720c578832225bcb1bf00a76c9793e3910'
basis=[t/q[66:] for q in txt(aa/'BASIS.sha256').splitlines()]
for row,p in zip(txt(aa/'BASIS.sha256').splitlines(),basis):assert h(p)==row[:64]
ref=aa/'replacement/payload/A1_DERIVED_FROM_06_SEED07.json'
spec=aa/'replacement/payload/WEIGHTS_07_E40.json'
assert h(ref)=='b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb'
assert h(spec)=='8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7'
before,after=js(basis[7]),js(spec)
assert js(basis[5])['seed']==seeds[0] and js(ref)==dict(js(basis[5]),seed=seeds[1])
assert after==dict(before,a1_eval_config=str(UP(before['a1_eval_config']).with_name(ref.name)))
assert basis[5].read_bytes()==basis[6].read_bytes()
assert ref.read_bytes()==basis[5].read_bytes().replace(b'"seed":20261006',b'"seed":20261007')
assert h(basis[9])=='643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192'
history=txt(e/'eval_4090_118_20261212/records/admin07_118_once_01.txt')
assert h(basis[9]) in history and h(e/'eval_4090_production_20261212/tools/compare_ledgers.py') in history
for i,s in enumerate(ss):
 q=js(basis[i])['fields']
 name=q['run_identity']['value']
 assert s in name and q['seed']['value']==q['data_order_seed']['value']==int(s)
 start=lines.index('attempt='+name)
 end=next((i for i,v in enumerate(lines) if i>start and v.startswith('attempt=')),len(lines))
 sub=lines[start:end]
 eph=[v for v in sub if v.startswith('epoch=')]
 assert len(eph)==[40,40,16][i] and all(z.startswith('epoch='+str(no)+' ') and z.endswith('pair=1') for no,z in enumerate(eph,1))
 if i==2:
  assert 'terminal absent' in sub and 'training_bound_live=1' in sub
  print('MTR nuPlan 08: 16 pairs only at 3258; no terminal at that time');continue
 last=json.loads(next(v[9:] for v in sub if v.startswith('end_last ')))
 run=js(basis[8]) if not i else after
 assert json.loads(next(v[9:] for v in sub if v.startswith('terminal ')))['rc']==0
 assert last['global_step']==110320 and last['epoch']==run['epoch']==40
 assert last['checkpoint_sha256']==run['weights_sha256'] and run['weights_sha256'] in eph[-1]
 assert name in last['checkpoint_path'] and run['run_id'][:16] in last['checkpoint_path'] and run['run_id'][:16] in run['weights']
 print('MTR nuPlan training',s,'40/40, recorded SHA matches E40 spec',run['weights_sha256'][:12])
# Check actual assignments from the bound source against the retained resolved A1.
# This executes the config-resolve and the real rejection block only. No model or external path is opened.
ec=e/'entry_r2'
for p in basis[3:5]:
 dic=js(p)['fields']['entry_code_sha256']['value']
 assert len(dic)==16 and all(h(ec/q)==v for q,v in dic.items())
sys.path.insert(0,str(ec))
import entry_config
assert P(entry_config.__file__).resolve()==ec/'entry_config.py'
from types import SimpleNamespace
import posixpath
class POSIXSemantics:
 path=posixpath
 sep=posixpath.sep
 def __getattr__(self,key):return getattr(actual_os,key)
actual_os=entry_config.os
for p in basis[:3]:
 train=js(p);mtr=train.pop('mtr')
 bound=e/'mtr0708_autoresume_20261212/entry_bound_142'
 assert (ec/'entry_config.py').read_bytes()==(bound/'entry_config.py').read_bytes()
 assert (ec/'train_entry.py').read_bytes()==(bound/'train_entry.py').read_bytes()
 with patch.object(entry_config,'os',POSIXSemantics()),patch.object(entry_config.entry_stop,'os',POSIXSemantics()):
  v=entry_config.resolve(train,'train')
 assert v['seed']==v['data_order_seed']==int(v['required_process_env']['PYTHONHASHSEED'])
 assert v['method_yaml']['sha256']==h(basis[12]) and v['upstream_config_yaml']['sha256']==h(basis[11])
 assert mtr['anchors']['sha256']=='c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa'
class Config(dict):
 __getattr__=dict.__getitem__
 __setattr__=dict.__setitem__
def extract(src,sel,scope):
 nodes=[v for v in ast.walk(ast.parse(txt(src))) if sel(v)]
 nodes.sort(key=lambda v:v.lineno)
 assert nodes
 exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),scope)
def effective(p):
 c=js(p);mopts=c.pop('mtr')
 val=entry_config.resolve(c,'train')
 assert int(val['required_process_env']['PYTHONHASHSEED'])==val['data_order_seed']==val['seed']
 assert val['method_yaml']['sha256']==h(basis[12]) and val['upstream_config_yaml']['sha256']==h(basis[11])
 assert mopts['anchors']['sha256']==mtr['anchors']['sha256']
 cfg=json.loads(txt(basis[5]),object_hook=Config)
 x={'values':val,'cfg':cfg}
 extract(ec/'train_entry.py',lambda v:isinstance(v,ast.stmt) and 202<=v.lineno<=212 and v.col_offset==4,x)
 for obj in (cfg,cfg.method):obj.MOTION_DECODER.INTENTION_POINTS_FILE=mopts['anchors']['path']
 return cfg
def validate(reference,current,problem):
 env={'Path':P,'spec':{'a1_eval_config':str(reference)},'json':json,'eval_cfg':current}
 try:
  extract(basis[9],lambda q:(isinstance(q,ast.Assign) and q.lineno==23) or (isinstance(q,ast.FunctionDef) and q.name=='path_free_diff') or (isinstance(q,ast.stmt) and 89<=q.lineno<=92 and q.col_offset==4),env)
 except ValueError as ex:
  assert problem and str(ex).startswith('model config differs from a1') and env['other']==[problem]
 else:
  assert not problem and env['other']==[]
a6,a7=map(effective,basis[3:5])
assert dict(a6,seed=seeds[1])==a7
validate(basis[5],a6,None)
validate(basis[5],a7,'/seed')
validate(ref,a7,None)
for s0 in (seeds[0],seeds[2]):validate(ref,dict(a7,seed=s0),'/seed')
validate(ref,dict(a7,max_num_agents=a7['max_num_agents']+1),'/max_num_agents')
print('PC only. Real config resolver and comparison block, A1 plus actual explicit overlay. Original 06 passes. Old 07 refused at /seed. New 07 matches. Wrong seed 06,08 and wrong agent count rejected. Not a model run.')
jobs={}
for key in txt(basis[13]).splitlines():
 name,d=key.split()
 file=basis[13].parent/(name+'.json');assert h(file)==d
 job=js(file)
 assert job['name']==name and name.endswith('_s07') and job['mode']=='real' and job['purpose']=='check' and job['seed']==seeds[1]
 assert job['build_module']=='formal_model_118' and job['formal_config_sha256']==h(basis[4])
 assert UP(job['lineage']).name==spec.name and job['checkpoint_sha256']==after['weights_sha256']
 assert job['gpu_uuid']=='GPU-911e7491-9515-5b40-860a-2a3e24c60be8' and not job['strict'] and job['windows_total']==2915
 assert all('ABSENT '+job[x] in history.splitlines() for x in ['ctl','out','spool'])
 jobs[name]=job
assert len(jobs)==7 and len({v[c] for v in jobs.values() for c in ['out','ctl','spool']})==21
assert len({v['windows_jsonl_sha256'] for v in jobs.values()})==1
assert len({tuple(v['selection']) for v in jobs.values() if v['kind']!='originals'})==1
assert [v['batch'] for v in jobs.values()]==[128,128,1,128,64,1,128]
assert [v['workers'] for v in jobs.values()]==[3,3,8,3,3,3,3]
print('Seven 07 check job identities, shared 32-window selection on 6, one all-window originals, 21 distinct outputs; no issue.')

for f in ['PRE_RECEIVE.sha256','ROLES07.sha256']:
 pins=txt(aa/f).splitlines()
 assert all(h(t/x[66:])==x[:64] for x in pins)
assert h(aa/'PRE_RECEIVE.sha256')=='d03374a2174fc54a45c5dffefb8ef3ed60bbc463ca723562e249c1d3023e4807' and h(aa/'ROLES07.sha256')=='89ceb92561d201e332fb3883c6d28591aa912344ad7044c82f0b0a452d9f1c97'
assert h(aa/'receive07.py')=='c60ba79e7ffe6bb0692e2a5b948d8bb15bf9cc4b62d05cb7f1b6c9f173005a4d'
assert h(aa/'synthetic_receive07.py')=='a3ed97bc7386dcd408e7c3f4701a06852bbf7cf0c5b6b3a9ab8594e72a1cae38'
rs=subprocess.run([sys.executable,'-IB','-X','utf8',str(aa/'synthetic_receive07.py')],capture_output=True,cwd=aa,check=True)
assert rs.stdout.decode().splitlines()==[x for x in txt(aa/'RUN_RECEIVE_01.txt').splitlines() if x!='EXIT=0']
print('MTR 07 receipt projection: original synthetic suite matched, rejection cases',rs.stdout.count(b'REJECT '),'no live receipt')
for nm,folder,files in [('DenseTNT',j/'tree',tree),('S5',nc,js(nc/'FILES.json'))]:
 candidates=[txt(folder/rel) for rel in files if rel.endswith('.py')]
 assert all('A1_EVAL_CONFIG.json' not in code and 'formal_model_118' not in code for code in candidates)
 print(nm,'direct .py check for A1_EVAL_CONFIG and formal_model_118 references',len(candidates),'none')
assert all(b'A1_EVAL_CONFIG.json' not in v and b'formal_model_118' not in v for v in newm.values())
print('WF 241: no literal A1_EVAL_CONFIG or formal_model_118 in 64 members. This is not a runtime proof.')

assert "keys=tuple(ids)" in newm['code/bridge.py'].decode() and "w.identity==ledger.windows[i]['window_id']" in newm['code/bridge.py'].decode()
assert b'np.searchsorted([19, 44], excess' in newm['code/actions.py']
assert cfg['peer']['mig_uuid']==idx['source_identity']['PIN142']['mig_uuid']
print('WF K31: 19/44 and ledger ID in the selected code. S3 path verified at the simulated caller, no claim of site operation.')
assert json.loads(admin(10438))==dict(census=[5867,9,5858],matched_commits=3,rank_equal=False)
print('WF WOMD: 5867,9,5858; commit pins 3; rank_equal false. Noise mapping unresolved.')
proto=txt(ml/'phaseC08_1118.out')
assert 'PARENT 4021607 True' in proto and 'certificate_produce 3217429 True' in proto and 'COUNT certificate 3325 1856826' in proto
print('139 observation 11:14:40: 3325 windows, 1856826/3150786 actions, C not closed')
print('END. Checks cover named records, not unpublished rows, current site files or certification.')
