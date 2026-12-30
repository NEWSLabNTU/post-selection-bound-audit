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

import json
stage={"ol102":["cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/stdout.txt","709eace80407b52a656c1b4aac8b24a0b82a9c791ee8fed47131ef0c6ccedf53"],"ml102":["cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/meta.json","dc84cf42a92c342aa8757a741df3d3a264d956379f41b52fb658bdc08c935452"],"zl102":["cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl102":["cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/request.txt","9536030555f4d691bded7adfe149dac90261a59d42e481b92a013abf3891d686"],"eoutM":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/P06_JOIN_12902.json","54ad31baa01bb609d41c58e3b212e7ec2651bd899fe39ce812ca6570c541b575"],"mt30m2":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_ASSEMBLY_30L.md","9f4de480e8604731fe2744cb6fcfbe52696a9e7be3e29ebf5de4a465aabdef76"],"mt30m3":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_ASSEMBLY_30L.txt","eb3b343a1404443d4904685e9bd54bd7795cb364d80204a9e6c2ed90116aed7a"],"cl30m1":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/attach/l/L30.md","cbf814b98c10803b3000c3d2d4f5b629f24023d3a1c31ffc1c6b8470144bcc6c"],"cl30m2":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/attach/l/CLAIMS_L30.txt","27fe477279aa24d2b09e9e21c21f4aedd80107d0372942a96fa58f63bd000a34"],"wf30m1":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/a/k/l/HOST_L.md","5105d4fe782734eed5cd35293eed7ba5e7539ea1886182d01086af51f2d73203"],"wf30m2":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/i/j/a/k/l/CLAIMS_HOST_L.txt","276b878f8b4856e39120ae442b92d9c53901d3ae1b0a73250f9e64d60e4d50aa"],"womd30m0":["cl1328_wf_origin/aux_wf_28k/step_30k/install_30l/HANDOFF_INSTALL_30L.md","93845926068218c5c2395a6530abbfa466d8ed6b57af13109994b98d31c8a83b"],"womd30m1":["cl1328_wf_origin/aux_wf_28k/step_30k/install_30l/CLAIMS_HANDOFF_INSTALL_30L.txt","8a16d4ec0a4cd5a4d886a5b0e3051296756fe08f302faf11e5a6741c5865505f"]}
new={k:read(*v) for k,v in stage.items()}
for k,c in [('mt30m2','mt30m3'),('cl30m1','cl30m2'),('wf30m1','wf30m2'),('womd30m0','womd30m1')]:
 assert sha(new[k]).encode() in new[c] and new[c].splitlines()[-1]==b'RESULT: PASS'
m=json.loads(new['ml102'])
assert m['n']==12902 and m['rc']==0 and m['host']=='10.4.42.241'
assert m['request_sha256']==sha(blobs['eLp']) and new['rl102']==blobs['eLp'].replace(b'\n',b'\r\n')
assert new['zl102']==b'' and m['stderr_sha256']==sha(b'') and m['stdout_sha256']==sha(new['ol102'])
a=json.loads(new['eoutM'])
r=json.loads(new['ol102'])
assert r['runtime_observed']==pack.config(parts)[0]['runtime'] and r['scope']==pack.SCOPE and not r['authorization']
assert not a['authorization'] and a['control']==r['control'] and a['interval_ns']==[r['begin_ns'],r['end_ns']]
assert a['origin']=='P06_JOIN_30J/12902/'+m['stdout_sha256']
for name in ('runtime_observed','disks','log_meta'):
 p=a['packets'][name]
 assert p['body']==r[name] and p['scope']==r['scope'] and p['origin']==a['origin']
assert all(r['control'][k] is True for k in ('writable','searchable','attempt_absent'))
meta=dict(r['log_meta'])
held=json.loads(Path('cl_mainline_coord_resume_20261226/takeover/pc_log_holding_30k/holder_pair.json').read_bytes())
assert meta.pop('regular') is True and meta==held['observed']['station_log']
print(m['start'],m['end'],'#12902 rc=0 sealed-metadata, runtime, scope and handoff agree, attempt absent, authorization=false')
for point in r['disks']['rounds']:
 print([(k,p['f_bavail']*p['f_frsize']) for k,p in point['parents'].items()])
print('Administrative pairs for MTR assembly, independent P09 handler, WF host and W06 software match')
