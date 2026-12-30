from hashlib import sha256
from pathlib import Path
import ast, json
from datetime import datetime, timezone, timedelta
def h(b): return sha256(b).hexdigest()
f={"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C4738":["cl_mainline_coord_resume_20261226/takeover/abmeter29k/r4/AB29K01/status.sh","25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"],"watchAB":["cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md","eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"],"cwatchAB":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AB_WATCH_29K_r2.txt","aeb03be265559d249ace7af02b23c7aea754d33bdaac6d7386ce22c56a14eb4a"],"C4836":["cl_mainline_coord_resume_20261226/takeover/wfmeter29k/status.sh","9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"],"watchWF":["cl_mainline_coord_resume_20261226/takeover/P12_WF_WATCH_29K.md","856478ba932acd861f17228f05f14fadeb7cda6e4e7ec02e292bcc2b515fef68"],"cwatchWF":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WF_WATCH_29K.txt","e8a01830dc4270b8eab3040359e42f36d2d376629b344443dc441ef834a450ba"],"ol93":["cl131_post_seed2_tools/phase_b/ssh_log/12893_10.4.42.241/stdout.txt","a3c262f23e33d1ab088166165bd158721193ba1441769e326ed1f527a358b60e"],"ol94":["cl131_post_seed2_tools/phase_b/ssh_log/12894_10.4.42.241/stdout.txt","b81e73a62efb6a87a20d84e9d8415386a3f153baa1c01ca694bc490a5c514036"],"ol97":["cl131_post_seed2_tools/phase_b/ssh_log/12897_10.4.42.241/stdout.txt","b09d491f4972ce07babb00d74a6732d7ed89da639487cd8225eb597bf54b3fce"],"ml97":["cl131_post_seed2_tools/phase_b/ssh_log/12897_10.4.42.241/meta.json","d8ed4f9207213b9f52d46825f97de7cd3f9a9b535adea7ec00d072f227128648"],"zl97":["cl131_post_seed2_tools/phase_b/ssh_log/12897_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl97":["cl131_post_seed2_tools/phase_b/ssh_log/12897_10.4.42.241/request.txt","3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"],"ol98":["cl131_post_seed2_tools/phase_b/ssh_log/12898_10.4.42.241/stdout.txt","13c34b2c8e6487ddf4c5f65bb828799aaa2f7d224d6bd65f5bc34d9b378ba5b2"],"ml98":["cl131_post_seed2_tools/phase_b/ssh_log/12898_10.4.42.241/meta.json","aa3bab63a8a4dabd9100cefea420d16d3c4570bb192a986ef4ae02ab81ca7b63"],"zl98":["cl131_post_seed2_tools/phase_b/ssh_log/12898_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"rl98":["cl131_post_seed2_tools/phase_b/ssh_log/12898_10.4.42.241/request.txt","102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"]}
data={k:Path(p).read_bytes() for k,(p,pin) in f.items()}
assert all(h(data[k])==v for k,(p,v) in f.items())
def j(k):return json.loads(data[k])
def encode(x):return (json.dumps(x,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(',',':'))+'\n').encode('ascii')
for i in ('97','98'):
 m=j('ml'+i)
 assert m['n']==12800+int(i) and m['host']=='10.4.42.241' and m['rc']==0 and not data['zl'+i] and m['end']>=m['start']
 assert m['stdout_sha256']==h(data['ol'+i]) and m['stderr_sha256']==h(b'')
 assert h(data['rl'+i].replace(b'\r\n',b'\n'))==m['request_sha256']
 assert m['request_sha256']==f[{'97':'C4738','98':'C4836'}[i]][1]
 print(m['n'],m['start'],m['end'],'rc 0')
for r in ('watchAB','watchWF'):
 assert f[r][1].encode() in data['c'+r] and data['c'+r].splitlines()[-1]==b'RESULT: PASS'
 assert f["C3895"][1].encode() in data[r]

for prev,cur in [('93','97'),('94','98')]:
 a,b=j('ol'+prev),j('ol'+cur)
 assert all(a[k]==b[k] for k in ('bind','attempt','start_ns','hz')) and b['state']=='RUNNING'
 delta=(b['worker']['cpu_ticks']-a['worker']['cpu_ticks'])/b['hz']
 assert delta>0
 print(b['attempt'],b['state'], 'elapsed_s', (b['sample_ns']-b['start_ns'])/1e9,'delta_cpu_s',delta,'peak_worker_B',b['worker']['peak_rss_bytes'])
