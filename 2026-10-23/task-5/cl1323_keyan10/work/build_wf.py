from c23 import *
import zipfile,csv,ast
f=p21/'candidate/wf'; plan=json.loads(t(f/'WF21.json'))
assert not plan['authority'] and not plan['release'] and plan['A']==plan['B']==plan['O_receipts']==None
assert h(f/'WF21.json')=='9309e50bd9751d1cd98bfc814785402bb919c2d44afcbc1f476b706cc250bffb'
assert h(f/'LAYOUT21.tsv')==plan['layout']
pins=plan['code']; wire=lambda a:(json.dumps(a,sort_keys=True,separators=(',',':'))+'\n').encode()
assert hashlib.sha256(wire(pins)).hexdigest()==plan['plan_code']
srcs={}
for line in t(f/'LAYOUT21.tsv').splitlines():
    pin,key,path=line.split('\t')
    assert h(T/path)==pin
    if key.startswith('wf16/'):
        assert pins[key]==pin and key not in srcs
        srcs[key]=T/path
        if key.endswith('.py'):ast.parse(t(T/path),feature_version=(3,10))
assert len(srcs)==78
for rel in ['cl1304_keyan10_execution/wayformer/ADMIN39.tsv','cl1312_wf_a_site/WF-A-CL1312-a01/custody.json','cl1314_wf9_parent/RECEIPT_WF9_9654.json']:
    x=T/rel
    srcs['admin/'+x.name]=x
assert {key:h(x) for key,x in srcs.items()}==pins
rows=list(csv.DictReader(t(srcs['admin/ADMIN39.tsv']).splitlines(),delimiter='\t'))
assert len(rows)==len({(v['seed'],v['segment'],v['original_console']) for v in rows})==39
assert all(v['rc']=='0' and v['sealed']=='True' for v in rows)
assert all(sum(int(r['seed'])==s for r in rows)==13 for s in (6,7,8))
u=T/'cl1323_wf_origin'
for l in t(u/'SHA23.txt').splitlines():
    v,n=l.split('  ',1)
    assert h(T/n)==v
boot=T/'cl1316_wf_main/bootstrap.py'
assert h(boot)=='f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c'
series={str(20261000+int(r['seed'])):r['seal_printed_sha256'] for r in rows if r['segment']=='actions'}
assert len(series)==3
out=B/'WF21_tree.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as target:
    for key,x in sorted(srcs.items()):
        entry=zipfile.ZipInfo(key);entry.create_system=3;entry.external_attr=0o100600<<16
        target.writestr(entry,x.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(out) as incoming:
    assert incoming.testzip() is None and len(incoming.namelist())==81
    assert {key:hashlib.sha256(incoming.read(key)).hexdigest() for key in incoming.namelist()}==pins
parts=dict(authorization=False,code=plan['plan_code'],bootstrap=h(boot),zip_sha256=h(out),
           bytes=out.stat().st_size,full_actions=series,p7=[v['seal_printed_sha256'] for v in rows])
with (B/'WF21_static.json').open('xb') as dst:dst.write(wire(parts))
print('PASS',len(srcs),len(rows),h(out),h(B/'WF21_static.json'))
