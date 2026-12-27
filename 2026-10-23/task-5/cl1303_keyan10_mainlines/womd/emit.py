from context3 import *
import difflib
src=identify('W07').read_text('utf8')
s=src
def replace(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
replace('import r9_input as adapter','import r9_input as adapter\nimport adapter_r3 as boundary')
replace('files=[__file__,adapter.__file__,','files=[__file__,boundary.__file__,adapter.__file__,')
replace('def scoring(name,seed,ordered,db,meta,provider,short):','def scoring(name,seed,ordered,db,meta,provider,short,verifier,pin):')
replace('prof["calibration_disposition"]=meta["training_status"]','prof["calibration_disposition"]=meta["training_status"]\n    prof["training"]=meta["training_profile"]')
replace('        if key==VIEWS[0]:main=design','        if verifier is not None:\n            boundary.compare_private(verifier,pin,seed,key,result,scenes)\n        if key==VIEWS[0]:main=design')
replace('    # Dormant until signed activation.', '    raise RuntimeError("CL1303 static candidate only: no provider release")\n    # Dormant until signed activation.')
replace('    with ExitStack() as stack:\n        ordered,dbs=bind(cfg,stack)\n','''    receipt=boundary.before(runtime,cfg,pin)
    verifier=runtime.independent_reference(pin) if cfg["scope"]=="E9" else None
    need((verifier is not None)==(cfg["scope"]=="E9"),"verifier domain")
    with ExitStack() as stack:
        ordered,dbs=bind(cfg,stack)
''')
replace('                need(status in ("pending_absent","pending_invalid"),','                need((status=="pending_control" and cfg["scope"]=="E9") or (cfg["scope"]=="T1" and status in ("pending_absent","pending_invalid")),')
replace('            b["training_status"]=status','''            b["training_status"]=status
            b["training_profile"]=boundary.consume_training(runtime,pin,seed,db.checkpoint,cfg["scope"])
        if verifier is not None:
            need(verifier.commit_inputs_and_reference(pin,receipt) is True,"independent controls prior to comparison")''')
replace('ordered,*dbs[seed],source,short)','ordered,*dbs[seed],source,short,verifier,pin)')
replace('                runtime.accept(seed,receipts[seed])','                need(runtime.accept(seed,receipts[seed]) is True,"durable acceptance")')
replace('        p,parts[seed]=accepted','        need(runtime.confirm_receipt(pin,seed,receipts[seed]) is True,"accepted identity")\n        p,parts[seed]=accepted')
replace('    j["receipts"]=receipts','''    j["receipts"]=receipts
    if verifier is not None:
        need(verifier.compare_joint_inside(pin,j,products,parts) is True,"joint K6 comparison")''')
replace('    (out/"joint.json").write_bytes(encode(j))\n    (out/"restricted_summary.json").write_bytes(encode(disclosure(j)))','''    need(runtime.commit_restricted(pin,encode(j),encode(disclosure(j)),receipts) is True,"restricted terminal receipt")''')
out('womd/main_candidate_r3.py',s)
out('womd/reader.diff',''.join(difflib.unified_diff(src.splitlines(True),s.splitlines(True),'main_candidate_r2.py','main_candidate_r3.py')))
t=[('draft','function','first','last','status')]
for k in ('J64','J73','J75'):
    p=identify(k)
    tree=ast.parse(p.read_text('utf8'))
    for r in tree.body:
        if isinstance(r,ast.FunctionDef):t.append((p.name,r.name,r.lineno,r.end_lineno,'AST only, no execution'))
tab('womd/STATIC.tsv',t)
print('AST',len(t)-1)
