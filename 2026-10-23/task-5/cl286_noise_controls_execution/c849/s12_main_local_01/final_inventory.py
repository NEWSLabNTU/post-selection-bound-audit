"""Final artifact hashes and transparent scope cutoff; no acceptance execution."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
report=R/'REPORT_S12_LOCAL_CLOSEOUT.md'
receipt=(R/'CLAIMS_REPORT_S12_LOCAL_CLOSEOUT.txt').read_text(encoding='utf8')
assert receipt.strip().splitlines()[-1]=='RESULT: PASS'
assert 'draft sha256 after fill: '+sha(report) in receipt
coverage=json.loads((R/'scope/final_01/coverage.json').read_bytes())
review=json.loads((R/'CODE_REVIEW_COVERAGE.json').read_bytes())
out=dict(report_sha256=sha(report),receipt_pass=True,scope_cutoff=coverage,
         closure_tail='The snapshot-taking call return, this inventory invocation/return, final file-hash readback and user-facing final delivery follow the captured cutoff. No candidate/acceptance/remote operation is permitted in this tail.',
         limits='Original call/return streams preserved; encrypted messages not decoded; source review complements direct-shell transport search.',
         files={str(p.relative_to(R)):sha(p) for p in sorted(R.rglob('*')) if p.is_file()})
with (R/'DELIVERY_INVENTORY.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(report_sha=out['report_sha256'],files=len(out['files']),scope_cutoff=coverage)))
