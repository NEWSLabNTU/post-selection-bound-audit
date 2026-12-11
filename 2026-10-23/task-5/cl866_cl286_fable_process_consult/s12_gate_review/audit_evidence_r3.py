"""Independent retained-evidence checks; no acceptance process or target execution."""
from pathlib import Path
import hashlib,json,importlib.util,io,contextlib
R=Path(__file__).resolve().parent;T=R.parents[1];D=T/'cl286_noise_controls_execution/c849/s12_main_local_01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
rows=[]
def eq(n,a,b):rows.append(dict(name=n,observed=a,expected=b,match=a==b))
def inv(p):return {str(f.relative_to(p)):sha(f) for f in p.rglob('*') if f.is_file()}
eq('report',sha(D/'REPORT_S12_LOCAL_CLOSEOUT.md'),'64530a57846f621676c349b7b793d7ee2f57e234e94caf1b0ab4beed2218cfa9')
receipt=(D/'CLAIMS_REPORT_S12_LOCAL_CLOSEOUT.txt').read_text(encoding='utf8')
eq('document PASS',receipt.strip().endswith('RESULT: PASS'),True)
eq('receipt identity','draft sha256 after fill: '+sha(D/'REPORT_S12_LOCAL_CLOSEOUT.md') in receipt,True)
inventory=load(D/'DELIVERY_INVENTORY.json')
for n,h in inventory['files'].items():eq('delivery '+n,sha(D/n),h)
eq('delivery completeness',sorted(set(inv(D))-set(inventory['files'])),['DELIVERY_INVENTORY.json'])
for line in (D/'REPORT_S12_LOCAL_CLOSEOUT.md').read_text(encoding='utf8').splitlines():
 p=[v.strip() for v in line.split('|')]
 if len(p)==4 and p[1]=='sha':eq('claim '+p[0],sha(T/p[2].removeprefix('T5\\')),p[3])
step=load(D/'records/STEP0.json')
for root,before in step['snapshots'].items():eq('preserved '+root,inv(Path(root)),before)
for n,h in load(D/'records/PRE_RUN_PINS.json').items():eq('pin '+n,sha(D/n),h)
review=load(D/'CODE_REVIEW_COVERAGE.json')
eq('review blocks',len(review['coverage']),28)
for n,s in review['sources'].items():eq('review source '+n,sha(Path(s['path'])),s['sha256'])
pf=load(D/'records/PREFLIGHT_r2.json')
eq('preflight terminal',[pf['passed'],pf['completed'],pf['first_error']],[True,True,None])
eq('preflight count',len(pf['checks']),45)
for x in pf['checks']:eq('primitive '+x['check'],x['observed'],x['expected'])
audit=load(D/'records/SAVED_AUDIT.json')
eq('executor readback size',len(audit['checks']),355)
for x in audit['checks']:eq('saved row '+x['check'],x['observed'],x['expected'])
eq('suite rc',int((D/'records/RUN.exit.txt').read_text(encoding='utf-8-sig')),0)
suite=load(D/'records/RESULT.json');modes=['positive','named_import','forbidden_access','helper_failure','publication','stalled_child']
eq('suite modes',list(suite['cases']),modes)
total=0;owned_count=0
expected_errors={'forbidden_access':'PermissionError: S11 forbidden filesystem operation: open','helper_failure':'RuntimeError: S11 planned helper failure after authentication','publication':'RuntimeError: S11 planned publication faults completed'}
for mode in modes:
 rec=D/'records'/mode;case=D/'cases'/mode/'F4main';w=case/'main_witness'
 before=load(rec/'BEFORE.json');after=inv(case)
 eq(mode+' before',{k:after.get(k) for k in before},before);eq(mode+' after',after,load(rec/'AFTER.json'))
 added=set(after)-set(before)
 eq(mode+' additions bounded',all(Path(n).parts[0]=='main_witness' for n in added),True)
 eq(mode+' forbidden additions',[n for n in added if n.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json','.tmp'))],[])
 checks=load(rec/'CHECKS.json');total+=len(checks)
 for x in checks:eq(mode+' '+x['check'],x['observed'],x['expected'])
 cmd=load(rec/'COMMAND.json')
 for n,h in cmd['harness_pins'].items():eq(mode+' launch '+n,sha(D/n),h)
 eq(mode+' argv path',cmd['argv'][2],str(case/'amendment04/cl286_truth.py'))
 for src in load(case/'LOCAL_FIXTURE_SOURCES.json')['copy_origins']:eq(mode+' original '+src['asset'],sha(case/src['asset']),sha(Path(src['source'])))
 eq(mode+' checker',sha(case/'check_main.py'),sha(D.parent/'s7_f4_01/payload/check_main.py'))
 exit=load(rec/'EXIT.json');stdout=(rec/'stdout.txt').read_text(encoding='utf8')
 answers=[json.loads(s.split(' ',1)[1]) for s in stdout.splitlines() if s.startswith('MAIN_MODULE_PASS ')]
 if mode=='named_import':
  eq('named refuses',exit['rc']!=0,True);eq('named exact cause','S11 named import rejected' in (rec/'stderr.txt').read_text(encoding='utf8'),True);eq('named no spawn',w.exists(),False)
  continue
 owned_count+=1;o=load(w/'ownership.json');c=load(w/'closeout.json');tr=load(w/'child_trace.json');transport=load(w/'transport.json')
 eq(mode+' parent rc',exit['rc'],0);eq(mode+' ppid',o['parent_pid'],exit['pid']);eq(mode+' child exited',o['child_alive'],False)
 eq(mode+' child known',o['child_exit'] is not None,True);eq(mode+' trace binding',[tr['pid'],tr['ppid']],[o['child_pid'],o['parent_pid']])
 eq(mode+' auth stage',[tr['stage'],tr['authenticated_returns'],tr['access'],tr['hook_armed'],tr['hook_activations']],[mode,1,None,False,0])
 eq(mode+' clean closeout',[c['ok'],c['errors']],[True,[]]);eq(mode+' ownership',c['ownership'],o);eq(mode+' transport',c['transport'],transport)
 events=[json.loads(s) for s in (w/('CL822_SCOPE_%s.jsonl'%o['child_pid'])).read_text(encoding='utf8').splitlines()]
 eq(mode+' forbidden scope',[n for n,f in events if n.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json'))],[])
 if mode=='positive':
  eq('positive marker count',len(answers),1);eq('positive empty',transport['kind'],'empty');eq('positive terminal',[o['child_exit'],o['timed_out']],[0,False])
  spec=importlib.util.spec_from_file_location('original_checker',case/'check_main.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
  buf=io.StringIO()
  with contextlib.redirect_stdout(buf):mod.verify(case,answers[0]);mod.negative(case,answers[0])
  (R/'ORIGINAL_CHECKER_READBACK_r3.txt').write_text(buf.getvalue(),encoding='utf8')
 elif mode=='stalled_child':
  eq('stall terminal',[o['timed_out'],o['child_exit']!=0,transport['kind']],[True,True,'empty']);eq('stall no success',answers,[])
 else:
  eq(mode+' terminal',[o['timed_out'],o['child_exit'],transport['kind']],[False,40,'receipt'])
  rr=load(w/'returned_receipt.json');eq(mode+' receipt binding',rr,transport['payload'])
  for k,v in dict(role='A1',seed='20261006',epsilon=None,status='stopped',opens=0,closes=0,gets=0,error=expected_errors[mode]).items():
   eq(mode+' receipt '+k,[k in rr,type(rr.get(k)).__name__,rr.get(k)],[True,type(v).__name__,v])
  eq(mode+' no marker',answers,[])
eq('driver check total',total,121);eq('observed children',owned_count,5)
out=dict(passed=all(x['match'] for x in rows),count=len(rows),delivery_files=len(inventory['files']),preserved_files=sum(len(v) for v in step['snapshots'].values()),checks=rows)
with (R/'AUDIT_EVIDENCE_r3.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print(json.dumps({k:v for k,v in out.items() if k!='checks'}));print('failed',json.dumps([x for x in rows if not x['match']]))
