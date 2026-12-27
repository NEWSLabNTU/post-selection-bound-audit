from c23 import *
import ast
wf23=T/'cl1323_wf_origin'
code=p21/'candidate/wf'
refs=[wf23/'SHA23.txt',B/'rvwf23.txt',B/'WF21_static.json',code/'WF21.json',code/'LAYOUT21.tsv',
 T/'cl1313_keyan10/wf/readers39/independent.py',T/'cl1313_keyan10/wf/readers39/cl259_core.py',
 T/'cl1311_keyan10/FREEZE_WF_CL1311.md',T/'cl1308_keyan10/wf/MODULE_WOMD_v0_6_CL1308.txt',
 T/'cl1307_keyan10/REQUEST_NEXT_CL1307_r2.md',f21]
a=json.loads(t(B/'WF21_static.json'))
assert len(set(a['p7']))==39 and h(B/'WF21_tree.zip')==a['zip_sha256']
assert not a['authorization']
need=set()
for n in ast.walk(ast.parse(t(wf23/'cpu23.py'))):
 if isinstance(n,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='EVIDENCE' for k in n.targets):
    need=set(n.value.args[0].func.value.value.split())
assert len(need)==18
wire=dict(draft_only=True,active=False,release=False,scope='WF-MAIN-CL1313-a01',authority=None,
   submit_after='accepted O plus real scheduling records and outer exits',references={str(x.relative_to(T)):h(x) for x in refs},
   evidence_required=sorted(need),actual_O=None,actual_grants=None,
   A=dict(freeze_three=True,code=a['code'],zip_sha256=a['zip_sha256'],bootstrap=a['bootstrap'],
   numbers=dict(tol_mm=1e-7,tol_feature=1e-10,eps=1e-9),comparison='absolute with zero relative tolerance, discrete choices exact',
   units=dict(tol_mm='mm for loss and S comparisons, native unscaled N6 projection for tau',tol_feature='native feature units',eps='dimensionless bootstrap prefix'),timestamp_required=True),
   B=dict(requires_A=True,role='first_read_W3_12b',items=[*range(1,9),*range(11,16)],seeds=[20261006,20261007,20261008],attempts=1,
   p7_evidence=h(B/'WF21_static.json'),restricted_only=True,cv_upper_strictly_negative_before_table=True,
   other_reads=False,additional_purposes=[],downstream_release=False))
out=P/'WF_AB_DRAFT.json'
with out.open('x',encoding='utf8',newline='\n') as f:json.dump(wire,f,indent=2,sort_keys=True)
print(h(out))
