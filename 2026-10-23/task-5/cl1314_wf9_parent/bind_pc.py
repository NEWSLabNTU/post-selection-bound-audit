"""Original operator only after the coordinator relays exact independent release.
No automatic sending or acceptance. Input to the original logged wrapper only.
"""
from pathlib import Path as P
import hashlib,json,base64,os
D=P(__file__).resolve().parent
T=D.parent
J=T/'cl1314_keyan10'
K=T/'cl436_womd_reader_implementation/s12/records/cl436_formal_presign'
def sha(b):return hashlib.sha256(b).hexdigest()
def fixed(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError('HOLD')
    return b
def wire(z):return (json.dumps(z,sort_keys=True,separators=(',',':'))+'\n').encode()
def source_commit():
    # Only the nine registered metadata tuples contribute. No identifiers returned.
    x=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/indexes'
    ex=fixed(x/'EXCLUDED_INPUT_WINDOWS.jsonl','ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d')
    src=json.loads(fixed(K/'S3_READ_SET_241.json','5a33f4f1e5975ab717c0f850a2f45f58a6893e71a95a767e27866a2ff95b5d8f'))['files']
    reg=json.loads(fixed(K/'SOURCE_S3_SHA256_REGISTRY_241.json','09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34'))['digests']
    rows=[]
    for line in ex.splitlines():
        r=json.loads(line);sid=r['scenario_id']
        rows.append([r['superset_index'],sid,src[sid]['path'],src[sid]['stat'],reg[sid]])
    if len(rows)!=9 or len(src)!=len(reg) or len(src)!=5867:raise ValueError('HOLD')
    return sha(wire(sorted(rows)))
def bind(chain_sha,review_path,review_sha,release_path,release_sha):
    c=json.loads(fixed(D/'CHAIN.json',chain_sha))
    for n,d in c['files'].items():fixed(D/n,d)
    for n,d in c['approvals'].items():fixed(J/n,d)
    fixed(P(review_path),review_sha)
    fixed(P(release_path),release_sha)
    z=(D/'ENTRY.zip').read_bytes()
    g=wire(dict(run='WF9-CL1314-a01',owner=c['approvals']['OWNER_WF9.txt'],
                request=c['approvals']['REQUEST_WF9_CL1314_r2.md'],claims=c['approvals']['CLAIMS_REQUEST_WF9_CL1314_r2.txt'],
                review=review_sha,release=release_sha,chain=chain_sha,zip=sha(z),files=c['files']['FILES.json'],
                source_commit=source_commit()))
    raw=(D/'dispatch.sh').read_bytes().replace(b'@ZIP@',base64.b64encode(z)).replace(b'@GRANT@',base64.b64encode(g)).replace(b'@GH@',sha(g).encode())
    for n,b in [('ACTIVE.json',g),('SEND_ONCE.sh',raw)]:
        with (D/n).open('xb') as f:
            f.write(b);f.flush();os.fsync(f.fileno())
