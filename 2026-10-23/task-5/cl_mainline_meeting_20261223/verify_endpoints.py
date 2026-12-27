"""Verify signed endpoint projections against the original paired seed products."""
from pathlib import Path
import json,hashlib,math
from statistics import fmean
def log(n,h,prefix=b""):
 p=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(str(n)+'_10.4.42.241')
 s=(p/'stdout.txt').read_bytes()
 meta=json.loads((p/'meta.json').read_bytes())
 sha=lambda raw: hashlib.sha256(raw).hexdigest()
 assert sha(s)==h==meta['stdout_sha256'] and meta['rc']==0 and sha((p/'request.txt').read_bytes().replace(b'\r',b''))==meta['request_sha256']
 assert s.startswith(prefix)
 return json.loads(s[len(prefix):].lstrip())
A=log(10414,'8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21')

E=log(10416,'704db1c71828746a8007426d3af8e6393630eaaf9b5fb9df923c017c7378c05f')
src=Path('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json').read_bytes()
assert hashlib.sha256(src).hexdigest()=='1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'
ade=json.loads(src)['endpoints']
d=E['aggregates']
p=E['verification']
assert p['gate_receipt']=='8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21'
assert p["endpoints"]["joint"]=="7b4bca486066cfa01bd9df5f980124817ca9693d9490bbb0a3ae9b073377e70b"
assert all(A[k+'_sha256']==p[k] for k in ('status','release','terminal'))
assert p['products']=={s:v['products_sha256'] for s,v in A['seeds'].items() if v['gate']['pass'] is True}
seeds=('20261006','20261007','20261008')
assert set(d)==set(p['endpoints'])==set(seeds)|{'joint'}
pair=('W4_FDE','W2_FDE')
cols=('E_FDE','H_FDE','Hdel_FDE')+pair
for id,row in d.items():
    pooled=id=='joint'
    keys=pair if pooled else cols
    assert set(row)==set(keys)
    for i in keys:
        x=row[i]
        assert x['support']==5858 and x['unit']=='mm' and math.isfinite(x['point'])
        if pooled:
            assert set(x)=={'point','unit','support'}
            assert abs(x['point']-fmean(d[s][i]['point'] for s in seeds))<1e-9
        else:
            assert set(x)=={'point','unit','support','se_mm'} and 0<=x['se_mm']<math.inf
    print(id, ' | '.join(f"{i}: {row[i]['point']:.5f}" + ("" if pooled else f" (SE {row[i]['se_mm']:.5f})") for i in keys))
for i in pair:
    x=ade[i[:2]]
    print(i[:2],"original 30-frame ADE", x['point'], "A95", x['A95'], "AF", x['AF'])
print('PASS. 17 endpoint fields, identity chain, two pooled point estimates. No pooled endpoint SE or interval.')
