from pathlib import Path
import json,re,hashlib
def sha(b): return hashlib.sha256(b).hexdigest()
def checked(k,f,h):
    b=Path(f).read_bytes()
    if sha(b)!=h: raise RuntimeError(k)
    return b
q={"wff0":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/host06.sh","5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14"],"wff1":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt","fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903"],"wff2":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/HANDOFF_HOST_30F.md","64d096df6e243876ace6e3ef477c7b4b951490babeca0468fd39e4fa136a2fc7"],"wff3":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/CLAIMS_HANDOFF_HOST_30F.txt","e93ffb5e6cfa4dfb8794c9aac6123e0c4297db0618cf7742ef052feff7b6fa60"],"ol63":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt","077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"],"ml63":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json","48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e"],"zl63":["cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"ol85":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stdout.txt","42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66"],"ml85":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/meta.json","3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0"],"rl85":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/request.txt","479966201d03370549fd0c49491c70fedc244ce523c9bea4f5ed6b7c0f54e753"],"zl85":["cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"ol83":["cl131_post_seed2_tools/phase_b/ssh_log/12883_10.4.42.241/stdout.txt","90e592b8d18797108bbba4078042a635d52c892d479a5fe40521ca173114fa1c"],"ol84":["cl131_post_seed2_tools/phase_b/ssh_log/12884_10.4.42.241/stdout.txt","e318679b5b2e1737d4af253263425a49ada55da9576107c2bc64ff43889ad205"],"zl83":["cl131_post_seed2_tools/phase_b/ssh_log/12883_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"zl84":["cl131_post_seed2_tools/phase_b/ssh_log/12884_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"ml83":["cl131_post_seed2_tools/phase_b/ssh_log/12883_10.4.42.241/meta.json","f022f4799226140198d09215533e45f2aa044bd5a7e6f3fc3e5653a2c1b1dd22"],"ml84":["cl131_post_seed2_tools/phase_b/ssh_log/12884_10.4.42.241/meta.json","7d5e5194befc6f179a3578d936a162b555ed5758946fd88a688be76029d97af3"],"ol80":["cl131_post_seed2_tools/phase_b/ssh_log/12880_10.4.42.241/stdout.txt","bad6ebaf573d3152d89eb5fc1db15acd8c1b002871ab9d437b11d9fe661ce904"],"ol81":["cl131_post_seed2_tools/phase_b/ssh_log/12881_10.4.42.241/stdout.txt","d515f70cf7d950fe3c1bcfe56046de2ead50b7a5397f6af736c534c7b09c909d"],"hostqt":["cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o\\joint_o\\origin2\\step_p\\step_q\\step_q2\\step_q3\\host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"sal75":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt","f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"],"met75":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json","0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"],"P09_HOST06_30F_r3":["cl_mainline_coord_resume_20261226/takeover/P09_HOST06_30F_r3.md","b2fc160cb4394100362bda59666978829ec181b0c6b5f8ba46c15d1a76f68252"],"cP09_HOST06_30F_r3":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_HOST06_30F_r3.txt","8ea18951bf3a307c0796a8c10957e3a5ee51422bef7e7498f78d78db16113669"]}
b={k:checked(k,*x) for k,x in q.items()}
def doc(k):return json.loads(b[k])
for n in (63,83,84,85):
    m=doc('ml'+str(n))
    assert m['host']=='10.4.42.241' and m['rc']==0 and m['n']==12800+n
    assert m['stdout_sha256']==sha(b['ol'+str(n)])
    assert m['stderr_sha256']==sha(b['zl'+str(n)]) and not b['zl'+str(n)]
for x,y in ((80,83),(81,84)):
    u,v=doc('ol'+str(x)),doc('ol'+str(y))
    assert all(u[k]==v[k] for k in ('attempt','bind','start_ns','hz')) and v['state']=='RUNNING'
    delta=(v['worker']['cpu_ticks']-u['worker']['cpu_ticks'])/v['hz']
    assert delta>0
    print(v['attempt'],v['sample_ns'],v['state'],'elapsed_s',(v['sample_ns']-v['start_ns'])/1e9,'worker delta_cpu_s',delta,'peak_rss_bytes',v['worker']['peak_rss_bytes'])
assert doc('ml85')['request_sha256']==sha(b['wff0']) and b['rl85'].replace(b'\r\n',b'\n')==b['wff0']
for k,t in [('wff2','wff3'),('P09_HOST06_30F_r3','cP09_HOST06_30F_r3')]:
    assert sha(b[k]).encode() in b[t] and b[t].splitlines()[-1]==b'RESULT: PASS'
src=b['wff0'].decode('ascii')
r=json.loads(re.search('^ROWS = (.+)$',src,re.M)[1])
e={k:v for k,v in re.findall(r'^(base|delta|entries|entry) ([0-9a-f]{64})$',b['wff1'].decode('utf-8-sig').replace('\r',''),re.M)}
o=doc('ol85')
p=doc('ol63')
assert len(r)==len(set(x[0] for x in r))==o['count']==9
assert sum(v[1] for v in r)==o['logical_bytes']==57279
assert sha((json.dumps(r,separators=(',',':'))+'\n').encode())==e['entries']
assert r[0][0]=='release06.py' and r[0][2]==e['entry']
assert e['base']==p['manifest'] and len(e)==4 and all(o[k]==v for k,v in e.items())
assert all(o[k]==p[k] for k in ('root','host','uid','code')) and o['identity'][0]==p['root'][0] and o['identity'] not in (p['code'],p['root'])
assert o['status']=='P09_HOST06_SOFTWARE_ONLY' and o['name']=='host06_30f' and o['inodes']==10 and o['allocated_bytes']>0
for k in ('python','version'): assert p[k].encode() in b['hostqt']
assert p['python']==doc('sal75')['exe_sha256'] and doc('met75')['stdout_sha256']==sha(b['sal75']) and doc('met75')['rc']==0
print('P09 SW host acceptance',o['status'],o['identity'],o['count'],o['logical_bytes'],o['allocated_bytes'],o['inodes'])
print('Earlier interpreter lock and 12875 byte identity agree. Release reconstruction unresolved. No data activation.')
