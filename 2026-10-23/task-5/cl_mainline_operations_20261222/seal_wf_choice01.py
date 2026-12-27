# PC-only supplemental version record. No research or remote call.
from pathlib import Path
import hashlib,datetime,json,os
root=Path(__file__).resolve().parent
ts=lambda:datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="microseconds")
h=lambda b:hashlib.sha256(b).hexdigest()
items=[["cl_mainline_operations_20261222/WF7B_JOINT_SCOPE_20261222_r3.md","cad1b8dc8b11f4f572ae22c510b63c23d4ced43f4f868c371a479abe51513464"],["cl_mainline_operations_20261222/CLAIMS_WF7B_JOINT_SCOPE_20261222_r3.txt","89032b1271b6d0a9ddbb8349a08f11c37ff57ec182c9f9fafbd52987cc53dc80"],["cl_mainline_operations_20261222/WF7B_JOINT_DECISION_20261222.json","37349eb5ede50db6966397b4e96b137d1b5ca552d792fe0c9f8d05bbd3528825"],["cl_mainline_operations_20261222/WF7B_PREINPUT_SEAL_20261222.json","ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/choice_r2.py","598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/synthetic_r3.py","511e1923695fdac369a5c078547a9fc074f8b86dbf6f631625d5542ebad44c40"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/check03.txt","e56ad446fbfb7c0797d912fe45801d0a45f438885688524654e748e3c6b5db86"],["cl_mainline_operations_20261222/audit_choice_join01.py","d55bc14f7ec4f8c9475a38ebd460eabc97b99d8385867839c968dc976556b299"],["cl_mainline_operations_20261222/records/choice_join01.txt","f176406aba852dcd6c22e90a0757e92f197a6bf1df050826fa3056e290bad187"],["cl_mainline_operations_20261222/WF7B241_BUILD_A01.md","4cd02008691ef2d46a1876ef294adbe225c770734daad3a790a0df12ef6ae642"],["cl_mainline_operations_20261222/records/audit_wf_build_prepared01.txt","6b9bc342dcbed2dbebfd53860d386af5d45e182f8d2c8e9f49b5240f448301c5"],["cl1330_keyan10/wf/approval22/preflight13/build01/issue_WF7B241_BUILD_A01/start.sh","8086a89552b27407d380b09d5cb88cf9d9a58bb56dfd52005e3ba8494a4df1ae"],["cl1330_keyan10/wf/approval22/preflight13/build01/issue_WF7B241_BUILD_A01/order.json","26ffa7bcb4ad0206b18ed043b24a0584a491353e0baa33f6cc928c65cc2bddd8"],["cl1330_keyan10/wf/approval22/addenda/after_host22.py","93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/choice.py","1f2744c5b60a8f93ffa6871c4d8542f033535312071863d07bc5b3e00398cc73"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/synthetic.py","63e01c2b69cb3396d30c404bfb85241fd258dfca1138af508fc221306e8a5943"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/check01.txt","c95615f2b3f6b05ec3c0182708dcf0958f2c87935d26a331fd7431d85d724bb3"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/synthetic_r2.py","5e1f2ae57e2a253c65ce0e825356941ad2b76ea36ea7995aecd5f4b98d66dcfb"],["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/choice22/check02.txt","053a21ace2b00e9235144063dfa2075689b5854c621b8ca448c9fe8f28b6c13b"]]
def get(i):return (root.parent/items[i-1][0]).read_bytes()
for i,(file,v) in enumerate(items,1):
 a=h(get(i))
 print(i,'observed',a,'expected',v)
 if a!=v:raise ValueError(file)
assert get(2).strip().endswith(b'RESULT: PASS') and ('draft sha256 after fill: '+items[0][1]).encode() in get(2)
assert b'rc=0 ' in get(7) and b'PC SYNTHETIC PASS' in get(9)
assert json.loads(get(13))['analysis_seal_sha256']==items[3][1]
assert json.loads(get(13))['truth_join'] is False
assert json.loads(get(3))['owner_reply']['id']=='01a29c0d-9e77-7dd0-af93-8653e1d71047'
d=dict(kind='Wayformer nuPlan 7b independent supplementary pre-input analysis binding',bind_by='Mainline-01a278fd-delegated-WF7B241',named_owner_answer='01a29c0d-9e77-7dd0-af93-8653e1d71047',
 scope=items[0][1],authority_and_audit=dict(items[:14]),failed_history_only=dict(items[14:]),version=items[4][1],
 prior_unchanged=items[3][1],entry='choice_r2.complete using the original after_host22.complete. Private optional computation only after successful primary commit in the same pass.',
 boundary='No issued site start, no input in transit or accessed per original staff and coordinator. Only development reference, software, PC preview and PC preparation. Lapses if earlier input is discovered.',
 output='Exploratory B_S D_I G_U and U I Z coverage. Only D_I vs zero has paired day and two-way nominal 98.75% bands.',
 truth_join=False,launch=False,writer=h(Path(__file__).read_bytes()),sealed_at=ts())
b=(json.dumps(d,sort_keys=True,separators=(',',':'))+'\n').encode()
f=root/'WF7B_JOINT_SEAL_20261222.json'
with f.open('xb') as z:
 z.write(b)
 z.flush()
 os.fsync(z.fileno())
assert f.read_bytes()==b
print('sealed',d['sealed_at'],'read back',ts(),'digest',h(b))
