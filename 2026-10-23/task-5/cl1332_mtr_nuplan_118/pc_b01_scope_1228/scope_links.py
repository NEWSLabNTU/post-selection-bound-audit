"""Static PC references only. No import or execution of the research source."""
from pathlib import Path
import hashlib, json, sys, traceback
from contextlib import redirect_stdout, redirect_stderr

W=Path(__file__).resolve().parent
T=W.parents[1]
files={
  "C2457": [
    "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
    "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
  ],
  "C2458": [
    "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
    "b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"
  ],
  "C2461": [
    "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md",
    "8b57812aff49ed1850e4bbde1c179a37f431f22d36a11d164a18a002f2b0f693"
  ],
  "C2620": [
    "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
    "61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"
  ],
  "C2621": [
    "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/COMPUTE_B01.sh",
    "f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7"
  ],
  "C2801": [
    "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
    "10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c"
  ],
  "C2854": [
    "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt",
    "409561cd487063ce21c7d43425e38c814aceb7cc23f24de9dd7dc5047f34d316"
  ],
  "C2855": [
    "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_early_P01.txt",
    "c8d9786111bad35570ab980f74297eda245243535200cc43000a17fd4515fe9c"
  ],
  "C2903": [
    "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
    "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
  ],
  "C2905": [
    "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
    "0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"
  ]
}
def check(key, observed, expected):
    print(key,'observed',observed,'expected',expected,flush=True)
    if observed!=expected or type(observed)!=type(expected):
        raise ValueError(key)
def same(key,left,right):
    check(key, left==right and type(left)==type(right),True)
def read_local(k,p,h):
    data=p.read_bytes()
    same(k+' local binding',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
def event(lines,n,k):
    a,b=lines[n-1].split(' ',1)
    check('L'+str(n)+' event',a,k)
    return json.loads(b)
def main():
    obj=json.loads(read_local('map',W/'B01_HANDOFF.in.json','b7362f3cb3e1532e7da0ead270de06f1ad3ad19df291de96e0d07cb866329a63'))
    L={k:read_local(k,T/p,h).splitlines() for k,(p,h) in files.items()}
    o,fields=obj['observed'],obj['source_fields']
    src,sh,b,p=L['C2620'],L['C2621'],L['C2801'],L['C2854']
    check('review-only fields','issue' in obj['authority'] and all(v is False or v is None for v in obj['authority'].values()),True)
    check('decisions still open',all(v is None for v in obj['unbound_for_future_review'].values()),True)
    check('applicability of previous plan','06、07' in L['C2461'][0],True)
    check('B01 historical source line count',len(src),329)
    same('embedded request lines 5-333 vs source 1-329',sh[4:333],src)
    same('B01 log script pin',b[2].split()[-1],files['C2621'][1])
    pins=json.loads('\n'.join(src[29:51]).split('=',1)[1])
    for name,k in [('gate_evidence_mtr.py','C2457'),('make_receipts_mtr.py','C2458')]:
        same('source mapping '+k,pins[name],files[k][1])
    req=event(b,6,'REQUEST')
    check('stage',o['stage'],req['stage'])
    check('seed',o['seed'],req['seed'])
    same('source SEED',src[20],'SEED='+str(req['seed']))
    same('source CK',src[17],"CK='"+req['checkpoint_sha256']+"'")
    check('model epoch pinned','checkpoint_epoch='+str(o['epoch']) in src[87],True)
    check('original packing',"packing='certificate',batch=1,mode='real',order='natural'" in src[95] and (o['packing'],o['batch'],o['order'])==('certificate',1,'natural'),True)
    check('device index',str(o['gpu_index']),b[4])
    check('B01 worker mapping',"'--workers',"+str(o['workers'])+',' in src[232],True)
    check('B01 limit mapping',"'--limit',"+str(o['limit'])+']' in src[219],True)
    args=src[219]+src[231]+src[232]
    for flag in fields['prior_argv_map']:
        check('historical flag '+flag,"'"+flag+"'" in args,True)
    check('no RANK as B10 input','rank' in args.lower(),False)
    check('certificate ledger not formal index',"'--cert-sha',TABLE['certificate']" in args,True)
    check('row key and order',fields['row_key'],['window','q','order'])
    row='\n'.join(L['C2457'][244:247])
    for key in fields['row_key']+fields['stored_fields']:
        check('informative row field '+key,key+'=' in row,True)
    check('gate commands only',"choices=('rank', 'b10', 'b10-worker')" in L['C2457'][288],True)
    check('nonzero stops before join',(src[239].strip(),src[241].strip()),('if rc: raise SystemExit(rc)',"parent['verified_complete']=join_full(parent)"))
    check('receipt requires pass',"b10['status'] == 'pass'" in L['C2458'][38],True)
    # Use the I01 complete event quoted in the approved report. Never follow a quoted path.
    quoted=L['C2903'][131].partition('contains "COMPLETE ')[2]
    parent=json.loads(quoted[:-1])
    pre=event(b,7,'PREREQUISITES')
    same('formal prerequisite',pre['indices'],{'formal':parent['indices']['formal']})
    for k in ('seed','checkpoint_sha256'):
        same('I01-B01 '+k,parent[k],req[k])
    check('B10 step exit',o['b10_step_exit'],event(b,11,'EXIT')['rc'])
    summary=event(b,12,'B10')
    check('B10 status',o['b10_status'],summary['status'])
    for role in ('sha','detail'):
        check('only a field reference '+role,role in summary,True)
    check('END versus B10',event(b,13,'END_08')['rc'],o['b10_step_exit'])
    check('B01 transport',b[15],'SSH_EXIT '+str(o['b01_transport_exit']))
    check('wrapper as recorded','包装器为 '+str(o['b01_wrapper_exit']) in L['C2905'][47],True)
    check('rank bound event seen',any(x.startswith('RANK_BOUND ') for x in b),o['rank_bound_in_b01'])
    check('B01 emitted completion',any(x.startswith('COMPLETE ') for x in b),False)
    other=event(p,11,'PACKING')
    same('P01 indices',{k:other[k+'_sha256'] for k in ('formal','certificate')},parent['indices'])
    same('P01 parent',event(p,13,'COMPLETE')['parent'],parent['sha'])
    check('P01 separate disposition',o['p01_status'],other['status'])
    check('P01 PC disposition','PACKING.status observed '+other['status'] in L['C2855'][48],True)
    print('Static interface links checked. No station access or model, no issue or release.')
with (W/'records/scope_links.txt').open('x',encoding='utf-8') as f,redirect_stdout(f),redirect_stderr(f):
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
