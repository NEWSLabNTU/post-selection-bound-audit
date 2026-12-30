"""Second section only. Check 118 mapping before local source display. No loader."""
import hashlib, re, sys, traceback
from contextlib import redirect_stdout,redirect_stderr
from pathlib import Path,PureWindowsPath
W=Path(__file__).resolve().parent
T=W.parents[2]
docs={
 'C2921':'cl1332_mtr_nuplan_118/exec/score_gates/make_cause_start.py',
 'C2920':'cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py',
 'C2922':'cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py',
 'C2923':'cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py',
 'C2924':'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/diag_map_selection_r2.py',
 'C2461':'cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md',
 'C2462':'cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md',
 'C2455':'cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md'
}
keys=["C13","C1800","C2455","C2461","C2462","C2591","C2592","C27","C2905","C2907","C2908","C2910","C2920","C2921","C2922","C2923","C2924","C2925","C2926","C3000","C3004","C3005","C3013","C3014","C3015","C3016"]
def eq(n,a,b):
    print(n,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(n)
def read(p,d):
    s=(T/p).read_bytes()
    eq(p,hashlib.sha256(s).hexdigest(),d)
    return s
def side(data,d):
    r=data.decode('utf-8-sig').splitlines()
    eq('last',r[-1],'RESULT: PASS')
    eq('filled',r[1],'draft sha256 after fill: '+d)
def take(s,ids):
    items=[(k,PureWindowsPath(p).as_posix(),h) for k,p,h in re.findall(r'^(C\d+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',s.decode('utf-8-sig'),re.M) if k in ids]
    eq('matched id count',len(items),len(ids))
    eq('distinct ids',len(set(k for k,_,_ in items)),len(ids))
    eq('distinct names',len(set(p.casefold() for k,p,d in items)),len(ids))
    eq('all names relative and nonempty',all(p and p not in ('.','undefined') and not PureWindowsPath(p).anchor and '..' not in PureWindowsPath(p).parts for _,p,_ in items),True)
    return {k:(p,h) for k,p,h in items}
def main():
    h='e6bc702e26c3f797d7ecff58916fed1ecba29810349162e263db6e22ab0a7b77'
    side(read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_CONTINUE_MTR_BOTH_LOCAL_20261228.txt','bf28683da41876ac9f51f65236b66215156da1549892706774e6090ce8e2af07'),h)
    refs=take(read('cl_mainline_coord_resume_20261226/takeover/CONTINUE_MTR_BOTH_LOCAL_20261228.md',h),keys)
    eq('section 2 + common count',len(refs),26)
    eq('explicit local sources',len(docs),8)
    fixed={'C2925':('cl_mainline_coord_resume_20261226/takeover/ADD_DEV08_PC_SOURCE_20261228.md','d81858653b9d2af9b3a2770d1cdeb45b924570d738e7505cd5d247ccde204360'),'C2926':('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ADD_DEV08_PC_SOURCE_20261228.txt','112c14862516cbed4078021046518a91ff6d45cf0c3ea7e8eae5614e0f2d3a25')}
    for k in fixed: eq(k,refs[k],fixed[k])
    raw={k:read(*refs[k]) for k in keys if k not in docs}
    for k,r in [('C2591','C2592'),('C2907','C2908'),('C2925','C2926'),('C3004','C3005')]:
        side(raw[r],refs[k][1])
    prior=take(raw['C2925'],docs)
    for k,p in docs.items():
        eq('direct '+k,refs[k][0],p)
        eq('same path and digest '+k,refs[k],prior[k])
    print('Direct mappings established. Only the eight named sources will be accessed as bytes.')
    for k,p in docs.items():
        read(p,refs[k][1])
    print('Static identity only. Existing gate evidence credited. No project imports or tests.')
with (W/'records/step0_read02.txt').open('x',encoding='utf-8') as f,redirect_stdout(f),redirect_stderr(f):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
