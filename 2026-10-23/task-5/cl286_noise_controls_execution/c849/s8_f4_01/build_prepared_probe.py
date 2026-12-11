"""Generate a streamable read-only probe and a base64-free identity ledger from authentic S7 preparation output."""
from pathlib import Path
import base64
import difflib
import hashlib
import json

dst=Path(__file__).resolve().parent
src=dst.parent/'s7_f4_01'
rawpath=src/'ssh_records_retry_01/03_prepare_once.stdout.txt'
sha=lambda data:hashlib.sha256(data).hexdigest()

def save(path,data):
    with path.open('xb') as stream:stream.write(data)

def build():
    raw=rawpath.read_bytes()
    statements=[]
    for ln in raw.splitlines():
        if not ln.startswith(b'P14_PREPARED '): continue
        obj=json.loads(ln[len(b'P14_PREPARED '):])
        packed=base64.b64decode(obj.pop('archive_base64'),validate=True)
        if sha(packed)!=obj['archive_sha256']:
            raise ValueError('S7 saved transport archive hash differs: '+obj['case'])
        statements.append(obj)
    if [r['case'] for r in statements]!=['F4a','F4b','F4c','F4d','F4e','F4old','F4main']:
        raise ValueError('S7 saved rows are not the expected seven')
    a=(src/'APPROVAL.json').read_bytes()
    if sha(a)!='6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175':
        raise ValueError('unexpected approval SHA')
    evidence=dict(source_sha256=sha(raw),approval_sha256=sha(a),payload_manifest_sha256=json.loads(a)['payload_manifest_sha256'],cases=statements)
    before=(src/'remote_readonly_probe.py').read_bytes()
    if sha(before)!='c13d60d3fdf4a7cee2e3ff8ee5ad334b3be6405cdf87113f633dae4e7a7181a9':
        raise ValueError('S7 prerequisite template SHA')
    template=before.decode('utf8')
    target="assert not os.path.lexists(root),'remote root occupied'"
    if template.count(target)!=1:
        raise ValueError('S7 absence assertion is not unique')
    helpers=(dst/'prepared_probe_checks.py').read_text(encoding='utf8')
    after=template.replace(target,helpers+'\nEXPECTED_PREPARED = '+repr(evidence)+'\nverify_prepared(root,EXPECTED_PREPARED)')
    save(dst/'PREPARED_EXPECTED.json',(json.dumps(evidence,sort_keys=True,indent=2)+'\n').encode())
    save(dst/'remote_readonly_probe.py',after.encode())
    diff=difflib.unified_diff(template.splitlines(True),after.splitlines(True),fromfile='s7/remote_readonly_probe.py',tofile='s8/remote_readonly_probe.py')
    save(dst/'PROBE_S7_TO_S8.diff',''.join(diff).encode('utf8'))
    print(json.dumps(dict(cases=len(statements),probe_bytes=len(after.encode()),source_sha256=sha(raw),probe_sha256=sha(after.encode()))))

if __name__=='__main__':
    build()
