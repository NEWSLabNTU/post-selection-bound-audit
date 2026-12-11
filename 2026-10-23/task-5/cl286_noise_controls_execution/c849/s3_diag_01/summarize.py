from pathlib import Path
import json,hashlib,difflib
D=Path(__file__).resolve().parent
load=lambda n:json.loads((D/n).read_bytes())
ops=load('operations.json');receipt=load('ipc_receipt.json');identity=load('loaded.json');before=load('before.json')
errors=[r for r in ops if r['outcome']=='raised']
same=[dict(path=r['path'],expected=before[r['path']],observed=r['sha256'],matched=before[r['path']]==r['sha256']) for r in identity['modules']]
result=dict(operation_errors=errors,receipt_status=receipt['status'],receipt_error=receipt.get('error'),actual_error=receipt.get('actual_error'),loaded_identity_checks=same,preservation=load('after.json'),returncode=load('RETURN.json')['returncode'],scope_limit='Python open/mutation hook only; listdir/scandir and shell outside hook; no complete OS audit claimed')
with (D/'SUMMARY.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2,ensure_ascii=False)
old=(D.parent/'REPORT_CL849_S2_STOP.md').read_text(encoding='utf-8')
new=(D/'REPORT_CL849_S2_STOP_r3.md').read_text(encoding='utf-8')
with (D/'STOP_REPORT_CITATION_FINAL.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original','citation-only-r3')))
print(json.dumps(dict(errors=[dict(operation=e['operation'],exception=e['exception'],errno=e['errno'],winerror=e['winerror']) for e in errors],source_identities=same,preservation=result['preservation'])))
