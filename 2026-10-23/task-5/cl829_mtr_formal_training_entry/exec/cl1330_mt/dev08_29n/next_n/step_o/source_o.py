"""Selective local source desk. Record raw versions without reading any target asset."""
from intake_o import here,root,pins,verified,eq,read
from pathlib import Path
from hashlib import sha256
import ast,sys,json,re
FOLDERS=["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01","cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01"]
PLAN="cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md"
NAMES=["access_io.py","scoring_entries.py","f3_inputs.py","preconditions.py","packing_gate.py","order_gate.py","cl807_forward.py","registered_scores.py","rehearsal_faults.py","wfledger/__init__.py","wfledger/history.py","wfledger/ledger.py","wfledger/packing.py","wfledger/radii.py","wfledger/scoring.py","wfledger/storage.py","mtr_binding.py"]
KNOWN={'access_io.py':18,'scoring_entries.py':17,'f3_inputs.py':22,'preconditions.py':19,
       'packing_gate.py':20,'order_gate.py':21,'cl807_forward.py':70,'wfledger/history.py':67,
       'wfledger/ledger.py':68,'wfledger/storage.py':69}
def H(data):return sha256(data).hexdigest()
def main():
    data=(root/PLAN).read_bytes()
    h=H(data)
    print('REG',h,PLAN)
    eq('original development reference',PLAN in read(31).decode('utf-8-sig'),True)
    old=[]
    pairs={}
    for folder in FOLDERS:
        subset={}
        for filename in NAMES:
            raw=(root/folder/filename).read_bytes()
            code=raw.decode('utf-8-sig')
            tree=ast.parse(code)
            hv=H(raw)
            if filename=='mtr_binding.py':
                expr=next(node for node in tree.body if isinstance(node,ast.Assign) and node.targets[0].id=='PLAN_SHA')
                old.append(ast.literal_eval(expr.value))
            print('SOURCE',hv,filename)
            if filename in KNOWN and folder==FOLDERS[0]:
                ref=KNOWN[filename]
                if ref in (17,18,19,20,21):
                    eq('pinned '+filename,hv,pins[ref][1])
                else:
                    print('linked version',filename,'same as historical C'+str(ref),hv==pins[ref][1])
            if folder==FOLDERS[0]:
                for obj in tree.body:
                    if isinstance(obj,ast.ImportFrom):print('from',filename,obj.lineno,'.'*obj.level+(obj.module or ''),*[v.name for v in obj.names])
                    if isinstance(obj,ast.Import):print('import',filename,obj.lineno,*[v.name for v in obj.names])
                print('seed literals',filename,[i+1 for i,line in enumerate(code.splitlines()) if re.search(r'2026100[67]|s0[67]\b',line)])
            subset[filename]=hv
        pairs[folder]=subset
    print('TEXT same plan in both historical modules',old[0]==old[1])
    print('TEXT both reference this candidate', [p==h for p in old])
    print('DIFFERENT MODULES',[name for name in NAMES if len({d[name] for d in pairs.values()})!=1])
    for name in ('registered_scores.py','wfledger/scoring.py','wfledger/ledger.py','wfledger/history.py','wfledger/radii.py'):
        tree=ast.parse((root/FOLDERS[0]/name).read_bytes())
        for obj in tree.body:
            if isinstance(obj,(ast.Assign,ast.AnnAssign)):
                print('top',name,obj.lineno,ast.unparse(obj)[:90])
    with (here/'records'/'origins_o.json').open('x',encoding='utf8') as f:
        json.dump(dict(original_plan=PLAN,plan_version=h,old_plan_equal=old[0]==old[1],same_text=[p==h for p in old],
                       sources=pairs),f,indent=2)
if __name__=='__main__':
    verified(Path(__file__),sys.argv[1])
    try:main()
    finally:verified(Path(__file__),sys.argv[1])
