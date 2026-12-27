from provision26 import *
import difflib
F=Y/'first'
old=T/'cl1323_keyan10'
z0=old/'work/WF21_tree.zip'
draft=json.loads(t(old/'WF_AB_DRAFT.json'))
for k,v in draft['references'].items():assert h(T/k)==v
assert draft['A']['zip_sha256']==h(z0)
pins0=T/'cl1321_keyan10/candidate/wf/WF21.json'
plan=json.loads(t(pins0))
static=json.loads(t(old/'work/WF21_static.json'))
assert sha(wire(plan['code']))==static['code']==draft['A']['code']
src=zipfile.ZipFile(z0)
diff=[]
def delta(key,v0,v1):
 assert v0!=v1
 ast.parse(v1,feature_version=(3,10))
 diff.extend(difflib.unified_diff(v0.decode().splitlines(True),v1.decode().splitlines(True),fromfile='prior/'+key,tofile='new/'+key))
 put(F/key,v1)
with zipfile.ZipFile(io.BytesIO(),'w') as unused:pass
data={}
for k,pin in plan['code'].items():
 b=src.read(k)
 assert sha(b)==pin
 if k=='wf16/receipts.py':v=z.read('receipts.py')
 elif k in ('wf16/operator_main.py','wf16/launch.py'):
  assert b.count(b'mtr06_release')==1
  v=b.replace(b'mtr06_release',b'shared')
 else:v=b
 if v!=b:delta(k,b,v)
 data[k]=v
assert len(data)==81
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as out:
 for k,v in sorted(data.items()):
  it=zipfile.ZipInfo(k);it.create_system=3;it.external_attr=0o100600<<16
  out.writestr(it,v,compress_type=zipfile.ZIP_DEFLATED)
zipdata=buf.getvalue()
check=zipfile.ZipFile(io.BytesIO(zipdata))
assert check.testzip() is None and len(check.namelist())==81
fresh={k:sha(check.read(k)) for k in data}
assert [k for k in fresh if fresh[k]!=plan['code'][k]]==['wf16/launch.py','wf16/operator_main.py','wf16/receipts.py']
put(F/'WF26_tree.zip',zipdata)
newplan=dict(plan,code=fresh,plan_code=sha(wire(fresh)),origin=h(pins0),order_entry=pins['FILES.json'],active=False)
del newplan['layout']
put(F/'WF26.json',wire(newplan))
newstatic=dict(static,bytes=len(zipdata),code=newplan['plan_code'],zip_sha256=sha(zipdata))
put(F/'WF26_static.json',wire(newstatic))
draft['A'].update(code=newplan['plan_code'],zip_sha256=sha(zipdata))
draft['B']['p7_evidence']=h(F/'WF26_static.json')
draft['provenance']={'prior':h(old/'WF_AB_DRAFT.json'),'planning':h(F/'WF26.json'),'O_layout':layout,'O_entry':pins['FILES.json'],'schedule':h(G),'prior_tree_retained':True,'tree':'/home/thsxw/WF-MAIN-CL1313-a01.entry26'}
put(F/'WF_AB_DRAFT26.json',wire(draft))
base=(T/'cl1323_wf_origin/cpu23.py').read_bytes()
rev=base.replace(static['code'].encode(),newstatic['code'].encode()).replace(h(pins0).encode(),h(F/'WF26.json').encode()).replace(b"(MAIN+'.entry')",b"(MAIN+'.entry26')")
delta('cpu23.py',base,rev)
put(F/'first.diff',''.join(diff))
print('PC only',newstatic['code'],h(F/'WF26_static.json'),h(F/'WF_AB_DRAFT26.json'),h(F/'first.diff'))
