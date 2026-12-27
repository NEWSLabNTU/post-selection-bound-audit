# Independent PC-only comparison of the installed software manifest with the stage proposal.
# No import of reviewed modules, no research file or model access.
from pathlib import Path, PurePosixPath as Posix
import ast,json,hashlib,zipfile,io
op=Path(__file__).resolve().parent
T=op.parent
A=T/'cl1330_keyan10/wf/approval22'
p=A/'preflight13/install01'
def check(key,actual,want):
 print(key, 'observed',actual,'expected',want,'match',actual==want)
 if actual!=want:raise ValueError(key)
def H(raw):return hashlib.sha256(raw).hexdigest()
def get(path,want):
 b=path.read_bytes()
 check(path.name,H(b),want)
 return b
def checked(path,want):return json.loads(get(path,want))
def scalar(b,name):
 for z in ast.parse(b).body:
  if isinstance(z,ast.Assign) and isinstance(z.targets[0],ast.Name) and z.targets[0].id==name:
   return ast.literal_eval(z.value)
 raise KeyError(name)
idx=checked(A/'issue13_r3/INDEX13.json','383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4')
seal=checked(op/'WF7B_PREINPUT_SEAL_20261222.json','ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761')
rec=checked(p/'issue_WF7B241_INSTALL_A01/accepted.json','dc8c4ff0d79f5163d6985af0b7c7936e3ac47c875c7a0aaae7e2eb7254818677')
inv=checked(p/'FUTURE_INVENTORY.proposal.json','7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502')
d=idx['source_identity']
a=inv['241']
g=inv['142']
s=a['writer_static']
r=Posix(a['root'])
raw=rec['result']['ticket']
check('recorded phase', (rec['result']['status'],raw['truth_join'],raw['phase_permit']), ('SOFTWARE_ONLY',False,False))
with zipfile.ZipFile(io.BytesIO(get(p/'INSTALL71.zip',raw['archive']))) as z:
 files={n:z.read(n) for n in z.namelist()}
check('received files',{n:H(v) for n,v in files.items()}==checked(p/'INSTALL71.json',raw['manifest']),True)
check('source',a['sources']=={n[5:]:H(b) for n,b in files.items() if n.startswith('code/')},True)
check('inventory peers',g['sources']==a['peer']['sources'],True)
check('same names',sum(n in a['sources'] for n in g['sources']),21)
check('different bytes',sum(x!=a['sources'][n] for n,x in g['sources'].items() if n in a['sources']),0)
for name,h in idx['selected_role_map'].items():
 if name.startswith('142/transport-or-forward/'):check(name,g['sources'][name.split('/')[-1]],h)
check('root',str(r),d['inputs_241']['candidate_root'])
check('GPU',g['mig_uuid'],a['peer']['mig_uuid'])
check('selected markings',(a['selected_csv']['path'],a['selected_csv']['sha256'],a['grouping_sha256']),(d['list_path'],d['LIST'],d['MAP']))
check('source projected identity',scalar(files['code/reference241.py'],'CL999C'),(d['build_receipt'],d['IDENT'],d['LIST'],d['historical_projection']['recordings'],d['historical_projection']['windows']))
check('grid pin',scalar(files['code/reference241.py'],'GRID'),d['time_grid'])
check('read fields',scalar(files['code/reference241.py'],'FIELDS'),('recording_id','actual_anchor_timestamp_us','start_token','start_timestamp_us'))
check('code subset',scalar(files['code/split.py'],'SEEDS'),(20261006,20261007,20261008))
check('file order',scalar(files['code/phase.py'],'ORDER'),['build','compare','project','s20261006','s20261007','s20261008'])
check('S14 inputs',scalar(files['writer/run_wf_dev_h5_v1.py'],'MANIFEST_FIELDS')==set(('recording_id','actual_anchor_timestamp_us','scenario_id','export_name','path','sha256')),True)
check('native origin',(s['scenario_root'],s['manifest_path_prefix']),(a['origin']+'/scenes',a['origin']+'/scenes/'))
check('native outputs',(s['output_root'],s['work_dir']),(str(r/'native'),str(r/'s14work')))
check('writer ceiling',s['limit_bytes'],128*1024**3)
for stem in ('writer','grid','anchor_grid','grouping_proof','environment','models','guard','wf_entry','wf_native','read_config','provenance_base_dataset'):
 b=(a if stem in a else s)[stem]
 name=str(Posix(b['path']).relative_to(r))
 check('bound '+name,H(files[name]),b['sha256'])
check('independent models table',g['models']['sha256'],a['models']['sha256'])
x,y=[json.loads(files['config/'+n]) for n in ('grid.json','anchor_grid_v1.json')]
for k,l in [('model_interval_us','model_interval_us'),('scene_frames','scene_frames'),('anchor_index','anchor_frame_index'),('score_frames','score_frames'),('eligibility_frames','eligibility_frames'),('converted_sdc_identity','converted_sdc_identity'),('cap','cap_per_recording'),('tolerance_us','inclusive_tolerance_us'),('stride_us','stride_us')]:
 check('grid '+k,x[k],y[l])
check('mask extent total',d['historical_projection']['windows']*x['score_frames'],144510)
check('no cross-shard',[x['no_cross_shard'],y['no_cross_shard_stitching']],[True,True])
check('truth join',seal['truth_join'],False)
check('seeds count',(len(idx['first_receipts']),len(seal['systems']),len(a['peer']['models'])),(3,3,3))
for seed,item,rr in zip((20261006,20261007,20261008),idx['first_receipts'],seal['systems']):
 model=a['peer']['models'][str(seed)]
 check('system',str(item['system'])==str(rr['system'])==str(seed),True)
 check('epoch'+str(seed),(item['checkpoint_epoch'],model['epoch']),(150,150))
 check('by-seed weight '+str(seed),model['checkpoint_sha256'],rr['checkpoint'])
 check('signed seed '+str(seed),item['checkpoint'],rr['checkpoint'])
 check('numerical mode '+str(seed),(model['model'],model['precision'],model['deterministic'],model['device']),('Wayformer','float32/highest',True,'cuda:0'))
print('PASS desk only. Actual source custody, stage authorization, numerical execution and private comparisons not inferred.')
