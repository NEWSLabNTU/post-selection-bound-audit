"""Read only the pre-existing PC administrative chain. No acceptance or station operation."""
from pathlib import Path
import json,hashlib,sys
M=Path(__file__).resolve().parent
assert sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and __debug__
p=M/'wf_admin_review_01.py'
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='da9abad8fd53adb6a7a498899f15ff9a172c106a135687bc37347240e60206ab'
a={'__file__':str(p),'__name__':'admin_only'}
exec(compile(raw,p.name,'exec'),a)
log,H,pack,decode=[a[x] for x in ('log','H','packed','decode')]
D=a['prefix']/'project_pc02/issue_WF7B241_PROJECT_A01'
ready=decode((D/'ready.json').read_bytes())
s=ready['begin'];r=ready['ready']
assert (s['n'],r['n'])==(10475,10481)
assert (s['meta'],r['meta'])==('f96da6c1f094f5faf2b5e5a408b7708c50b48b90b2c7fa33169073ce8576c34d','b022e62557dac9fbe75cd14fd6abdd2d09a5f518dca6cc262f228dac9b58d7c4')
t=dict(n=10482,meta='e756c8336e77f58999aeaded524a6595e65b8109e9f6e55f5a6f70b6bc0d3c8a',rc=0,
       start='2026-12-22T15:47:16+08:00',end='2026-12-22T15:47:16+08:00',
       stdout='c1b4184e590b3faab276404a62327bfaeff39754311dbe5d48f3d31e5808ca00',request='f0028845fd47a403eb40903a748707a559b2309eb058df166a5c9985e1155a30')
b,q,e=[log(D,obj,name+'.sh') for obj,name in ((s,'start'),(r,'status'),(t,'collect'))]
assert [x['status'] for x in (b,q,e)]==['STARTED','READY','COMPLETE']
assert e['order']==H((D/'order.json').read_bytes())=='b4bb6f33a99854a927279996caa41d54e5dc94090bee6c2273c76a200359df2e'
assert all(b[k]==q[k]==e[k] for k in ('issue','order','began','access','spent'))
assert 'placement' not in e and b['placement']==q['placement']==e['began']['placement']
assert e['receipt_sha256']==q['receipt_sha256']==H(pack({k:v for k,v in e.items() if k!='receipt_sha256'}))
assert e['wait_rc']==0 and e['checked']['pass'] is True
assert e['checked']['project_pin']['comparison_sha256']==decode((D/'order.json').read_bytes())['accepted_comparison']
print('status placement == terminal began.placement',b['placement'],'no top-level terminal placement')
print('complete',e['receipt_sha256'],'wait',e['wait_rc'],'checked',e['checked']['pass'])
print('pre-accept local evidence', {k:(D/k).exists() for k in ('accept.reserved','accepted.json')})
