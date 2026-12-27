from pathlib import Path
from hashlib import sha256
import json,re
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='01a2b128-d3b1-77b0-9946-f80f92866e50'
active=False
for n,line in enumerate(source.open('rb'),1):
    if turn.encode() in line:active=True
    if not active:continue
    j=json.loads(line)
    o=j.get('payload',{})
    if o.get('type') in ('custom_tool_call_output','function_call_output') and 'REFUSE C14 features.py has newer siblings: features_v1.py' in str(o.get('output')):
        print('first diagnostic, own record',source.name,'line',n)
        print(o['output'])
        break
folder=Path(__file__).resolve().parent
root=folder.parents[1]
base=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
catalog=base/'first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
def see(p,exp):
    y=p.read_bytes(); h=sha256(y).hexdigest()
    print(p.name,'observed',h,'expected',exp)
    if h!=exp:raise SystemExit(2)
    return y.decode('utf-8-sig')
see(folder/'REVIEW_MTR_WOMD_STATIONARY_SPLIT_20261226_R2_PROPOSED.md','7e6d7eb4788c5ed63cfb371a005b99b83a2640b344b337e7f62dc332cdbcfb23')
r=json.loads(see(catalog,'73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'))
for nm in ('fit29/features.py','fit29/features_v1.py'):
    rr=see(base/'first_read_two_kept/code'/nm,r['code'][nm]).splitlines()
    for i,ln in enumerate(rr,1):
        if nm.endswith('/features.py') and ('features_v1' in ln or 'v0 =' in ln) or nm.endswith('_v1.py') and ln.startswith(('def ctx_vec','def valid_frames','def last2_velocity','def path_length')):print(nm,i,ln)
print('Reason for a corrected advisory copy: the official candidate pins both files; one imports the other. Preserve C14, add second binding, mark reason according to the stated sibling rule. Identical scientific tests and script digests. Include 15:09 coordinator acknowledgement received after drafting, with two receipt bindings, no change to dispatch or first read.')
