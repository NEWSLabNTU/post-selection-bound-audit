from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "6517": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "6518": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "6532": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_mtr_install_pc29o_r2.txt",
  "b7389d8b930ad0d4c2ae5d23d26b1e46a36009bb8b2fcecfa4c319b650b803d2"
 ],
 "6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "6534": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "6535": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/pack_contact.py",
  "eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034"
 ],
 "6538": [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_08_SW_INSTALL_29O_r2.md",
  "6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd"
 ],
 "6539": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt",
  "c3440c55e472c2abc7fb9414f4f3183bf76276ebf983583ec5bc5d703d7a543e"
 ],
 "6540": [
  "cl_mainline_coord_resume_20261226\\takeover\\reserve_MTR_SW_29o.py",
  "2bfca5524b3e5e94a53cac7c788fb89055ab46cad2ffb716c939eeaae89b51fa"
 ],
 "6541": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/reserve_MTR_SW_29o.txt",
  "5d1a0c556ea92c35d3871bcb9acea2f4f15055de825ff19d83777e16a7acd1a2"
 ],
 "6542": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/MT08SW29O01.reserved",
  "4799411e7deceaa022bad8786f13b53c5da2d0d520ef7d459cdd2a59319b2ad3"
 ],
 "6543": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12846_10.4.42.241/meta.json",
  "c027e504e5f796082e57eac5bbb228f1b0ee414160b6fe3e4446e0babf53cc32"
 ],
 "6544": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12846_10.4.42.241/stdout.txt",
  "c0f4890832dd320cad942a5d017cb5414c9a45851e5de627f163a6e77a2e8b42"
 ],
 "6545": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12846_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6546": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12846_10.4.42.241/request.txt",
  "89e45e423e8b4c8feed375ebfe5f62abf058df8ead3bebd454941261640cb6cc"
 ],
 "6547": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/MTR_08_SW_console_29O.json",
  "b39ccc45cc51a2f7004a155f381d29e4606047980c13e61aba3c3d4eb795019d"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [6538,6533]:pair(j)
j,m,c,o=map(lambda i:json.loads(v[i]),[6542,6543,6518,6547])
check('outer rc',o['exit_code'],0)
check('inner rc',m['rc'],0)
check('same job',(m['host'],m['n'],j['n'],j['order'],j['key']),('10.4.42.241',12846,12846,pins['6538'][1],'MT08SW29O01'))
check('times',j['at']<m['start']<=m['end']<'2026-12-29T15:15',True)
check('exact raw request',m['request_sha256']==j['request']==pins['6517'][1]==c['wire_sha256'],True)
def raw(k):return Path(pins[str(k)][0]).read_bytes()
check('PC receipt CRLF',raw(6546)==raw(6517).replace(b'\n',b'\r\n'),True)
check('out pin',m['stdout_sha256'],pins['6544'][1])
check('err pin',m['stderr_sha256'],pins['6545'][1])
check('contract',len(raw(6517))==c['wire_bytes'] and raw(6544)==c['only_stdout'].encode('ascii') and raw(6545)==b'',True)
check('notice',o['output'].replace('\r\n','\n'),c['only_stdout']+'\n[ssh_log] #12846 host=10.4.42.241 rc=0\n')
print('INSTALLED SOURCE ONLY',m['start'],m['end'],c['member_count'])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
