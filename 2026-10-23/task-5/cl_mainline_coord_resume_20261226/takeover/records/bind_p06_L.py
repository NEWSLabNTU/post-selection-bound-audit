from pathlib import Path
import hashlib,types,sys
def sha(b):return hashlib.sha256(b).hexdigest()
def read(q,h):
 b=Path(q).read_bytes()
 assert sha(b)==h
 return b
src={"packk":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"eK0":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh.in","c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29"],"eLp":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh","40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c"],"eLr":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"P06_LOG_STAGE_30L_r4":["cl_mainline_coord_resume_20261226/takeover/P06_LOG_STAGE_30L_r4.md","5b89b8cace41275448cea615f2807dde13bf678aa622edc33f220e2d68311291"],"cP06_LOG_STAGE_30L_r4":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOG_STAGE_30L_r4.txt","c4fbec5b1d37600e57410aa4562490bbb7a704a62aace2defc73444d176f8245"],"s6passed":["cl_mainline_coord_resume_20261226/takeover/records/P06_LOG_STAGE_30L_recv.txt","6a0441e5f82c95bd6152ffd9fca8e26b04bb5dcca77a5764364abe25811e29a4"],"eK1":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"eK2":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt","1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"],"mtl2":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_ISSUE_30K.md","0e8afbcf9788042f38b5a5c3bebebf21cd2adec37cf35910e41fdcf20e7ff12b"],"mtl3":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_ISSUE_30K.txt","986bb5fdb66c31b84c67276fd33c5ca2b8239191816f3df893152330431f73dc"],"p6okL":["cl_mainline_coord_resume_20261226/takeover/records/OWNER_P06_LOG_30L.json","b68949b6a77793f9c1d21a8d23a83821f31c3e91bb1623b95cd771d2c3bc3f02"]}
blobs={k:read(*v) for k,v in src.items()}
for k,c in [('P06_LOG_STAGE_30L_r4','cP06_LOG_STAGE_30L_r4'),('eK1','eK2'),('mtl2','mtl3')]:
 assert sha(blobs[k]).encode() in blobs[c] and blobs[c].splitlines()[-1]==b'RESULT: PASS'
assert b'STAGED_PRIVATE' in blobs['s6passed']
def make(k):
 m=types.ModuleType(k)
 exec(compile(blobs[k],k,'exec',dont_inherit=True),m.__dict__)
 return m
pack=make('packk')
parts={k:read(*v) for k,v in pack.SOURCES.items()}
draft=pack.template(parts)
assert draft==blobs['eK0'] and len(parts)==15
real='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md'
pin='c20ee9a14f96221b27ca12a7f757c89f196bd40ec4ee984d8fd701def8827b3a'
assert pack.bind(draft,sha(draft),real,pin)==blobs['eLp']
assert pack.DEST==src['eLp'][0]
print('scope, receipts, 15 fixed software inputs, head confirmation, one literal and complete output verified')
print(pack.COMMAND)
print(len(blobs['eLp']),sha(blobs['eLp']))
