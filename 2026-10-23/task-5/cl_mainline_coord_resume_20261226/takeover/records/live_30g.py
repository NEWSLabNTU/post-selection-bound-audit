from hashlib import sha256
from pathlib import Path
import ast, json
from datetime import datetime, timezone, timedelta
def h(b): return sha256(b).hexdigest()
f={"hostqt":["cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o\\joint_o\\origin2\\step_p\\step_q\\step_q2\\step_q3\\host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"epin":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json","8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"],"eplist":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTACT_30G.json","d5df7d19671b44f2ba5396dc3a14f39bf08a05023d57c99b7745569bc9a5b7f3"],"p6req":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh","8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"],"p6con":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json","f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"],"sal75":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt","f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"],"href":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/REFERENCE_E.json","22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543"],"hreleaset":["cl_mainline_coord_resume_20261226/takeover/records/h5py_release_adoption30e.txt","e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"],"p9greq":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/swg.sh","742875d28afbddcb56f62032f74725ae88589b76b474b84e291e7932db9a84cd"],"clf0":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/f/P09F.zip","2d423ef1e169a4bd4e752f2d4a0858700381f3ad7cccc8b7c12c015c26fc4674"],"ol83":["cl131_post_seed2_tools/phase_b/ssh_log/12883_10.4.42.241/stdout.txt","90e592b8d18797108bbba4078042a635d52c892d479a5fe40521ca173114fa1c"],"ol84":["cl131_post_seed2_tools/phase_b/ssh_log/12884_10.4.42.241/stdout.txt","e318679b5b2e1737d4af253263425a49ada55da9576107c2bc64ff43889ad205"],"ml86":["cl131_post_seed2_tools/phase_b/ssh_log/12886_10.4.42.241/meta.json","a3997d9c7f481d9f16362f7ed232ab2c46034a9868afed082e41f01f9acc084f"],"ol86":["cl131_post_seed2_tools/phase_b/ssh_log/12886_10.4.42.241/stdout.txt","ee747634b70c74e20dfa2c1ce7b9e0d17431adc9f6255e75ea043cb234f722af"],"zl86":["cl131_post_seed2_tools/phase_b/ssh_log/12886_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl86":["cl131_post_seed2_tools/phase_b/ssh_log/12886_10.4.42.241/request.txt","15e96f028e2caf5cdbdff725008cd519850938f09f35afea86a7c70312e39db5"],"ml87":["cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/meta.json","9a032260d61408d8a1d8e8ff53c0b88d19b2a469b9d80d9b3a9c744ba958f7ed"],"ol87":["cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/stdout.txt","3d8f4fd8bd0fbf9c00717d9dee924785c8eb1a8ceaddf1a45c30035b1724a287"],"zl87":["cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl87":["cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/request.txt","9b54917dd206f740b2af812db987ecf38389134dafc98f06985163b91cb07c81"],"ml88":["cl131_post_seed2_tools/phase_b/ssh_log/12888_10.4.42.241/meta.json","9e9983de8fb530cd0bf42d18f045b1230ba3fd3418c0b7ebccae138bed61c809"],"ol88":["cl131_post_seed2_tools/phase_b/ssh_log/12888_10.4.42.241/stdout.txt","f8a225971f4ae14f47aa70f85b9902eb5d39746ebf1ee1bd25a2b2473a3aa109"],"zl88":["cl131_post_seed2_tools/phase_b/ssh_log/12888_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl88":["cl131_post_seed2_tools/phase_b/ssh_log/12888_10.4.42.241/request.txt","3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"],"ml89":["cl131_post_seed2_tools/phase_b/ssh_log/12889_10.4.42.241/meta.json","75c25f73caef40778bb0e414480bc46fc32456db44f72962d3518778dbf79cce"],"ol89":["cl131_post_seed2_tools/phase_b/ssh_log/12889_10.4.42.241/stdout.txt","d378469ec5d3460b1d41cbe94c989ffd350196b87244b92b140c93f3ad57d53f"],"zl89":["cl131_post_seed2_tools/phase_b/ssh_log/12889_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl89":["cl131_post_seed2_tools/phase_b/ssh_log/12889_10.4.42.241/request.txt","102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"]}
data={k:Path(p).read_bytes() for k,(p,pin) in f.items()}
assert all(h(data[k])==v for k,(p,v) in f.items())
def j(k):return json.loads(data[k])
def encode(x):return (json.dumps(x,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(',',':'))+'\n').encode('ascii')
for i in ('86','87','88','89'):
 m=j('ml'+i)
 assert m['n']==12800+int(i) and m['host']=='10.4.42.241' and m['rc']==0 and not data['zl'+i] and m['end']>=m['start']
 assert m['stdout_sha256']==h(data['ol'+i]) and m['stderr_sha256']==h(b'')
 assert h(data['rl'+i].replace(b'\r\n',b'\n'))==m['request_sha256']
 if i in ('86','87'):assert m['request_sha256']==f[{'86':'p9greq','87':'p6req'}[i]][1]
 print(m['n'],m['start'],m['end'],'rc 0')
sw=j('ol86')
assert sw['kind']=='CL812_SWG_ONLY' and sw['loader']==h(data['hostqt']) and sw['sha256']==h(data['clf0'])
assert sw['size']==len(data['clf0'])==10715 and sw['uid']==1000090
assert sw['root']==[2065,36447877] and sw['code']==[2065,36447878] and sw['oversight']==[2065,36447904]
assert sw['identity']==[2065,36448189] and sw['path']=='/home/thsxw/wf_cg_dev_29o_a01/P09F.zip'
p=j('epin')
c=ast.literal_eval(data['p6req'].decode().splitlines()[4].split(' = ',1)[1])
assert j('eplist')['source']=='APPROVED_SAME_BUILD_LOCK' and p['document']==h(data['hostqt'])
assert j('eplist')['sys_version_sha256'].encode() in data['hostqt'] and p['value']['file']==c['exe']
assert p['value']['version']==j('sal75')['reported']=='3.10.22' and c['exe']['path']==j('sal75')['python']
assert c['exe']['sha256']==j('sal75')['exe_sha256'] and c['exe']['sha256'].encode() in data['hostqt']
assert f['href'][1].encode() in data['hreleaset'] and b'rc=0' in data['hreleaset']
for row in [c['entry'],*c['available'].values()]:
 assert row['sha256']==j('href')['declared'][row['path'].split('site-packages/')[1]][0]
loaded=j('ol87')['loaded']
assert sorted(set(loaded))==loaded and len(c['required'])==20 and len(loaded)==25
assert set(c['required'])<=set(loaded)==set(c['available'])
obs={**{k:c[k] for k in ('entry','version','api','exe','host')},'native':{k:c['available'][k] for k in loaded}}
assert data['ol87']==encode(dict(kind='P06_H5PY_LOAD_30F',contract=h(encode(c)),observed=h(encode(obs)),loaded=loaded,authorization=False))
assert c['projection']==j('p6con')['h5py_pin_candidate']
print('P06 independent current software pins, no data authority',h(data['epin']),c['projection'])
for prev,cur in [('83','88'),('84','89')]:
 a,b=j('ol'+prev),j('ol'+cur)
 assert all(a[k]==b[k] for k in ('bind','attempt','start_ns','hz')) and b['state']=='RUNNING'
 delta=(b['worker']['cpu_ticks']-a['worker']['cpu_ticks'])/b['hz']
 assert delta>0
 print(b['attempt'],b['state'], 'elapsed_s', (b['sample_ns']-b['start_ns'])/1e9,'delta_cpu_s',delta,'peak_worker_B',b['worker']['peak_rss_bytes'])
