from pathlib import Path
from datetime import datetime, timedelta
import json,math,re,hashlib,sys
p=Path(__file__).resolve().parent
pins={"171":["cl1330_keyan10/mt/DECISION_07B.md","bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb"],"172":["cl1330_keyan10/mt/OWNER08P_r2.txt","aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2"],"177":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/startC08.out","4191993c4da7e45c15cb4e992e4ea1c833375bc75a0fb2c169e9602776225551"],"212":["cl1330_keyan10/mt/decision08p/resource.json","27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d"],"247":["cl1330_keyan10/mt/slot_trace07_139c.py","a1643d8cd67d2eb02c01edf4193e8b261e10dbdbb4c886df8a9301c548c5b09f"],"248":["cl1330_keyan10/mt/review_trace139r2.json","cc338a94281408a4e6822856c15acdfeac742133b10953888ff800c8c81e7d3b"],"249":["cl1330_keyan10/mt/slot_trace07_139c.json","802c11c417f002813019614705bcb1eb35a4f0f487d6832af08d023472790131"],"250":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_joint.out","4e1317db361ede3bcc0a00908f2284fb99d6473b1d48db21f42afb49f6e0b232"],"251":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_joint.status","14747aa62d853993348dc96b5ebcba2051108e9d966ff0dffc07e0b343ecc193"],"252":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_issue.out","fd0111bd6f52042bd584d53d8d8a9bf4f32b6e931095f92888d981e7e1292393"],"253":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_issue.status","dc5bb90ca4fc1810cac79614462a60ebaf83421e0813be70a7c1aed93441fd0a"],"254":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_collect04.out","5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39"],"255":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_collect04.status","92844da370b2fe5bd699af0135e1d405b91e3f9e90b76cfba6dc4b6189836599"],"256":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_after.out","a6ded1b82e4179d21119fd6889c8120d7029645766d45e89c8bbc5c4ce804185"],"257":["cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/trace139r2_after.status","34d98a51e67bd6800c68b8912f596e009a747ce53b86876aab74492ef57ce7ba"],"258":["cl829_mtr_formal_training_entry/exec/cl1330_mt/trace139r2/instrument.py","e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc"],"259":["cl829_mtr_formal_training_entry/exec/cl1330_mt/trace139r2/sharing139.py","f0b8e6d9853e962eeb2cb4d33077b84c1215424af83da2a13b835a42c1cf0a68"],"260":["cl829_mtr_formal_training_entry/exec/cl1330_mt/trace139r2/outer30.py","2faabba2faef0a18d5ba66dd02e1ffe608b69d8b996fcfa5de447729bb20a8dc"],"261":["cl131_post_seed2_tools/phase_b/ssh_log/10235_10.4.42.241/stdout.txt","19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6"],"262":["cl829_mtr_formal_training_entry/exec/cl1330_mt/trace241r6/instrument.py","e7abb1d342f19900c65d67f72472dfa1b7d76fd23202a8331ebd88d4e219b4fc"]}
def read(k):
    f,h=pins[str(k)]
    raw=(p.parent/f).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    return raw.decode('utf-8-sig')
raw={k:read(k) for k in map(int,pins)}
def js(k):return json.loads(raw[k])
lines=['Python '+sys.version.split()[0]+' summary-level only. 139 time is not offset-corrected unless stated.']
def log(*a):lines.append(' '.join(map(str,a)))
assert raw[258]==raw[262] and js(248)['scientific_release']==False
assert js(248)['joint']==pins['250'][1] and js(248)['slot_formatter']==pins['247'][1]
assert js(249)['budget_sha']==pins['248'][1] and js(249)['resource_sha']==pins['250'][1]
assert js(248)['resource08']==pins['212'][1]
for k in (251,253,255,257):
    assert js(k)[2]==0
assert js(254)['order']+'  order' in raw[252]
log('collect04 PC stamp',js(255)[1])
for k in (261,254):
    a=json.loads(next(x for x in raw[k].splitlines() if 'clamped_peak_mm' in x))
    assert a['started'] and a['state']=='CLOSED' and not a['hold'] and a['rc']==0
    assert not a['summary']['science'] and len(a['summary']['results'])==3
    for j,b in enumerate(a['summary']['results']):
        assert b['role']==j and b['first_effective']==b['clamp_layer'] and not b['knn_changed']
        log(a['seed'],j,b['first_continuous'],b['first_effective'],b['peak_mm'],b['clamped_peak_mm'], 'mm')
def sample(k):
    z=next(x for x in reversed(raw[k].splitlines()) if x.startswith('sample ')).split()
    return int(z[1])/1e9,int(z[2]),int(z[3])
t1,n1,a1=sample(250); t2,n2,a2=sample(256)
assert (n1,a1)==(731,438340) and (n2,a2)==(751,447892)
identity=str(tuple(js(249)[f] for f in ('boot','parent_tick','c_tick')))
assert t1<js(254)['summary']['end']/1e9<t2
assert identity in raw[250] and identity in raw[256] and str(js(249)['c_pid']) in raw[177]
log('08 C',n1,a1,n2,a2, 'short rate, not used for ETA',(a2-a1)/(t2-t1))
s=datetime.fromisoformat(raw[177].splitlines()[0]);after=datetime.fromtimestamp(t2,tz=s.tzinfo)
assert '3150786' in raw[177] and '5858' in raw[177]
for z,zmax in [(a2,3150786),(n2,5858)]:
    rate=z/(t2-s.timestamp())
    log('from first observed, NOT exact start',s,after,'fraction',z/zmax,'rate',rate,'remaining hours',(zmax-z)/rate/3600,'ETA machine',after+timedelta(seconds=(zmax-z)/rate))
log('joint room after charge',25656-12288-(12288-6444),'MiB. 08 final check not evaluated here.')
(p/'MTR.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
print(*lines,sep='\n')
