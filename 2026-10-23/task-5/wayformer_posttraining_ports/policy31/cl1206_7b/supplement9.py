"""CL1206 gate follow-up. PC public provenance only. No study or launcher imports."""
import ast,csv,hashlib,json,pathlib
P=pathlib.Path
q=P(__file__).resolve().parent
T=q.parents[2]
out=q/'supplement9'
p=q.parent
pr=T/'cl788_wayformer_ledger_stage_b/records'
x=p/'cl1134_xhost'
z=q/'host142r2'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def data(f):return json.loads(f.read_bytes())
def lines(f):return f.read_text(encoding='utf-8-sig').splitlines()
def put(name,obj):
 raw=(json.dumps(obj,sort_keys=True,allow_nan=False)+'\n').encode()
 with (out/name).open('xb') as f:f.write(raw)
 print(name,sha(raw))
 return sha(raw)
def need(ok):
 if not ok:raise ValueError('public sources disagree')
def tagged(f,tag):
 matches=[(n,json.loads(line[len(tag)+1:])) for n,line in enumerate(lines(f),1) if line.startswith(tag+' ')]
 (row,)=matches
 print(tag,row[0])
 return row[1]
def ref(e):return {k:e[k] for k in ('path','sha256')}
template=data(z/'models.template.json')
inv=data(z/'inventory.review.json')
ledger={int(r['seed']):r for r in csv.DictReader(lines(p/'cl1116_xhost/STEP1_FORMAL_LEDGER_IDENTITY_A01.tsv'),delimiter='\t')}
raw=lines(p/'cl1025_postfit/cl1120_rosters/records/raw.txt')
checks=lines(x/'records/ck41.txt')
inventory=lines(pr/'INVENTORY_S07_S08_20261205_01_RAW.txt')
s7=data(pr/'S07_FORMAL_AVAILABLE_BINDINGS_20261205.json')
progress=pr/'S08_STATUS_20261205_03_RAW.txt'
s8=tagged(progress,'S08_FORMAL_READY')
launched=tagged(progress,'CL788_S08_SEGMENTED_PROGRESS')['controller_launch']['checkpoint']
out.mkdir()
facts={}
common={}
for seed,number in [(20261006,35),(20261007,38),(20261008,41)]:
 name=str(seed)
 old=ast.literal_eval(raw[number-1])
 rid='formal-s'+name+'-v1'
 prefix='/tmp3/thsxw_wf/train/'+rid+'/'
 branch='b'+old['run_id'][:16]
 path=prefix+'checkpoints/epoch=150-'+branch+'.ckpt'
 h=ledger[seed]['checkpoint_sha256']
 need(old['root_id']==rid and old['branch_id']==branch and old['epoch']==150 and old['kind']=='checkpoint_complete')
 need(old['publication']['sha_readback'] is True and old['checkpoint_path']==path and old['checkpoint_sha256']==h)
 need(any(l.split()[:3]==[path,'182659484',h] for l in checks))
 need(any(l.split()==[name+'.ckpt','182659484',h,h] for l in checks))
 launch=x/('inputs41/'+name+'.json')
 need(sha(launch.read_bytes())==template['launch'][name]['sha256'])
 fields=data(launch)['fields']
 wanted=('seed','entry_code_sha256','bound_source_sha256','bound_import_sha256','site_pth_bindings','method_yaml','upstream_config_yaml','unitraj_root','interpreter_path')
 vals={k:fields[k]['value'] for k in wanted}
 need(vals.pop('seed')==seed)
 if common:need(vals==common)
 else:common=vals
 entry=data(q/'fit241'/(name+'.json'))['inputs']
 need(entry['run_id']==rid and entry['checkpoint_sha256']==h and entry['ledger_model']['model']=='Wayformer')
 for k in ('ledger_header_sha256','ledger_index_sha256'):need(entry[k]==ledger[seed][k])
 need(entry['ledger_model']['config_sha256']==ledger[seed]['configuration_sha256'] and entry['ledger_model']['source_sha256']==ledger[seed]['source_sha256'])
 if seed==20261006:
  source=pr/'s20261006_formal_first_readback/final_checkpoint.json'
  record=data(source)
  expected='1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54'
  need(sha(source.read_bytes())==expected and expected in '\n'.join(lines(pr/'FULL02_FORMAL06_READBACK_RAW.txt')))
 else:
  start=12 if seed==20261007 else 16
  lin,term,ck=[json.loads(l.split(' ',1)[1]) for l in inventory[start:start+3]]
  need(lin['seed']==term['seed']==ck['seed']==seed)
  need(lin['last'][-1]==old and ck['sha256']==h and ck['path']==path)
  for prev,nxt in zip(lin['last'],lin['last'][1:]):
   need(nxt['prev_same_branch']=={k:prev[k] for k in ['branch_id','checkpoint_sha256','epoch']})
  end=term['record']
  need(end['run_identity']==rid and end['run_id']==old['run_id'] and end['branch_id']==branch)
  need(all(end['last_complete_checkpoint'][k]==old[k] for k in ('checkpoint_path','checkpoint_sha256','epoch','global_step')))
  record=dict(seed=seed,terminal_state=end['terminal_state'],completed_epochs=end['completed_epochs'],epoch=old['epoch'],**ref(ck),terminal=ref(term),lineage=ref(lin))
  ready=s7['formal_ready_target_contents'] if seed==20261007 else s8
  if seed==20261008:need(record==launched)
  expected=ready['checkpoint']['sha256']
  need(ready['header']['sha256']==ledger[seed]['ledger_header_sha256'] and ready['formal']['sha256']==ledger[seed]['ledger_index_sha256'])
 need(record['epoch']==record['completed_epochs']==150 and record['seed']==seed and record['terminal_state']=='finished')
 need(record['path']==path and record['sha256']==h and record['lineage']['path']==prefix+'RUN_LINEAGE.jsonl')
 need(record['terminal']['path']==prefix+'runs/'+old['run_id']+'/run_end_record.json')
 need(sha((json.dumps(record,sort_keys=True,allow_nan=False)+'\n').encode())==expected)
 if seed==20261008:
  need(put('terminal08.json',record)==expected)
  template['terminal08']=dict(path=inv['root']+'/code/terminal08.json',sha256=expected)
 else:
  need(h==template['checkpoints'][name]['sha256'])
  template['checkpoints'][name]['path']=path
 facts[name]=dict(run=rid,run_id=old['run_id'],branch=branch,final_record_sha256=expected,metadata=record,
                  bytes=old['publication']['logical_bytes'],step=old['global_step'],ledger=ledger[seed])
 print('NUPLAN',seed,path,h,expected)
put('lineage.json',facts)
put('models.review.json',template)
print('common',[(k,len(v)) for k,v in common.items() if type(v)==dict])
deps={'status':'STATIC_ONLY','production_training_dependencies':common,
      'model_packages':template['distributions'],'staged_sources':inv['sources'],
      'writer_template':inv['writer_static'],'conversion_template':data(z/'conversion.template.json'),
      'projection_template':inv['projector'],'remote_paths_verified_now':False}
put('dependencies.json',deps)
print('SOURCE COUNTS',len(inv['sources']),len(template['distributions']),len(common['site_pth_bindings']['files']),len(inv['writer_static']['e_sha256']))
print('without spare',1314180231168-895910385788)
print('gap at 200 GB concurrent and 300 GB other',1395910385788-1314180231168)
