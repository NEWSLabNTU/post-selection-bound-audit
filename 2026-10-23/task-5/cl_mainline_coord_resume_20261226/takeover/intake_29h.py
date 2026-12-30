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
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3875": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WOMD_29A_EVIDENCE.md",
  "7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
 ],
 "3876": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WOMD_29A_EVIDENCE.txt",
  "df9adb94178c96ca24080acb6abd5222da74cea67f4459ddbc0a5b560d37f791"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3945": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/records/A19_29B_TERMINAL_12763.json",
  "5b709643449dc82aa314e5bffcfbf21897d49a9e1e25e5271481ae5e39277ae0"
 ],
 "3951": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_primary29d.txt",
  "3acad167805fe7cedfbabdac4c936b1f09e712b1a5a1ad8375f1d13660420de2"
 ],
 "3987": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
  "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
 ],
 "3988": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt",
  "55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"
 ],
 "3990": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt",
  "594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5"
 ],
 "3991": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "3992": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "3993": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "4011": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/second_receipt29.txt",
  "3174fdd9e60460d1f40934f8416212d48ecdb5595fcb416addcb94c3ca9c3f8a"
 ],
 "4020": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_PRIMARY_29_AND_QUEUE.md",
  "74cab5a0f81f61733a0c0ac64f5d8074bf69e67ec7ab5e7b8d051a1606ffb8fe"
 ],
 "4021": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_PRIMARY_29_AND_QUEUE.txt",
  "63fbbadd59c0a96b2483d2f17cc434a649d6f68b0572d440fffefcf70180db0e"
 ],
 "4022": [
  "cl1329_keyan11/primary_29a/block_29g/records/verify_29g.txt",
  "c0a06e6e8fe9b24b632b6e0fad77adcbb785036e4f137c894193eea00684d115"
 ],
 "4030": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_PRIMARY29_20261229.md",
  "06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4"
 ],
 "4031": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12764_10.4.42.241/meta.json",
  "75b46f9ff5d52becc2378b9f39392f76a42323cb0428b70f45a4cc9599e4beef"
 ],
 "4032": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12764_10.4.42.241/request.txt",
  "50c6dc104d474a14ab597bd3274c5e0ad127c456a20f84b10e898780fca5da57"
 ],
 "4033": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12764_10.4.42.241/stdout.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4034": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12764_10.4.42.241/stderr.txt",
  "bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"
 ],
 "4035": [
  "cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py",
  "48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"
 ],
 "4036": [
  "cl_mainline_coord_resume_20261226\\takeover\\link_dev0607_receipt26_r2.py",
  "77d87ce0b8a0a0fef5970c49e34afb124d7a30d05f668c142d0e24aeeddfb617"
 ],
 "4037": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4039": [
  "cl1329_keyan11\\deep_1225\\deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "4040": [
  "cl1329_keyan11\\deep_1225\\sec2\\deep_dt_b_02.py",
  "dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9"
 ],
 "4041": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "4042": [
  "cl1329_keyan11/primary_29a/block_29g/CLAIMS_HANDOFF_BLOCK_29G.txt",
  "73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a"
 ],
 "4043": [
  "cl1331_wf_nuplan_142/primary_29a/resource_29g/HANDOFF_P09_29G.md",
  "bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7"
 ],
 "4044": [
  "cl1331_wf_nuplan_142/primary_29a/resource_29g/CLAIMS_HANDOFF_P09_29G.txt",
  "ee363e52930e55acafddd4a9bd2e64328d21dcfbe5e3c94c4311f161b6119e79"
 ],
 "4045": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/HANDOFF_P06_29F.md",
  "0a813b2a1588ee386d187e2881dac161782369ee5ba844b8bc0eca807a1dcc96"
 ],
 "4046": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/CLAIMS_HANDOFF_P06_29F.txt",
  "941d6db83368a88168e88f346eb9e294596a55cea06cb43159f1516b51630620"
 ],
 "4047": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "4048": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "4049": [
  "cl1331_wf_nuplan_142\\primary_29a\\file29.py",
  "a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205"
 ],
 "4050": [
  "cl1331_wf_nuplan_142\\primary_29a\\connect29.py",
  "60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623"
 ],
 "4051": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
 ],
 "4052": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "4053": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\records\\accept_f.txt",
  "6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65"
 ],
 "4054": [
  "cl1331_wf_nuplan_142\\primary_29a\\resource_29g\\resource29g.py",
  "5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5"
 ],
 "4055": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_P06_APPOINTMENTS_29H.md",
  "11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"
 ],
 "4056": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_P06_APPOINTMENTS_29H.txt",
  "73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"
 ],
 "4057": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "4058": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt",
  "6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039"
 ],
 "4059": [
  "cl1331_wf_nuplan_142\\primary_29a\\resource_29g\\records\\cases29g.txt",
  "2605e4c0531a8c2cdc1017f6625805c36f2ec2e14d1ad3021ae3af7c34258284"
 ],
 "4060": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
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

for j in [3875,3987,4020,4041,4043,4045,4047,4055,4057]:pair(j)
import stat
note='06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4'
own=json.loads(v[4038])['user']
check('appointing message',own['id'],'01a2bdb4-680d-77a0-b642-6ae6d8aa8ecf')
for key in ('共用日志由统筹保管','P12 批准四格原域造数演练','不含任何读标签或评分许可','先起 Wayformer 与 AutoBot',note):
    check('owner '+key,key in own['content'][0]['text'],True)
check('specific note',pins['4030'][1],note)
for j in [4039,4040]:check('referenced source '+str(j),pins[str(j)][1] in v[4030],True)
for i in (4041,4043,4045,4057):
    for k in (i,i+1):
        exp={4041:'dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633',4042:'73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a',4043:'bc3de955319e7c3c91102a797cf9a3b818ef68ccc77471ad0fa69235a4b986b7',4044:'ee363e52930e55acafddd4a9bd2e64328d21dcfbe5e3c94c4311f161b6119e79',4045:'0a813b2a1588ee386d187e2881dac161782369ee5ba844b8bc0eca807a1dcc96',4046:'941d6db83368a88168e88f346eb9e294596a55cea06cb43159f1516b51630620',4057:'9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c',4058:'6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039'}
        check('handoff '+str(k),pins[str(k)][1],exp[k])
m=json.loads(v[4031])
check('contact no.',(m['n'],m['host'],m['rc']),(12764,'10.4.42.241',255))
check('contact time',(m['start'],m['end']),('2026-12-29T01:31:21+08:00','2026-12-29T01:31:36+08:00'))
for key,i in zip(('request','stdout','stderr'),[4032,4033,4034]):
    check('matched '+key,m[key+'_sha256'],pins[str(i)][1])
check('command',v[4032],'nvidia-smi --help >/dev/null')
check('stdout',v[4033],'')
check('timeout before session',v[4034].strip(),'ssh: connect to host 10.4.42.241 port 22: Connection timed out')
check('A19 prior',json.loads(v[3945])['detail'],'ssh_connect_timeout_before_session')
for src,ref in [(4041,4022),(4043,4059),(4045,4053)]:
    check('original in receipt '+str(src),pins[str(ref)][1] in v[src],True)
    check('PASS '+str(ref),'RESULT: PASS' in v[ref].splitlines(),True)
check('block negative cases',sum(s.startswith('REJECT ') for s in v[4022].splitlines()),8)
check('resource recorded comparisons',sum(' observed ' in s for s in v[4059].splitlines()),53)
check('probe labelled observations',sum(bool(re.match('^F[1-5] ',s)) for s in v[4053].splitlines()),47)
check('software bindings',(json.loads(v[3991])['bindings']['01_s06_f3.in'],json.loads(v[3991])['bindings']['witness.py']),(pins['4060'][1],pins['3993'][1]))
shared='cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
check('two references',["log = T5 / '"+shared+"'" in v[4035],"shared='"+shared+"'" in v[4036]],[True,True])
log=Path(shared)
for kind,p,t in [('parent',log.parent,stat.S_ISDIR),('log',log,stat.S_ISREG)]:
    try: f=p.lstat()
    except FileNotFoundError:
        print('metadata only',kind,'MISSING');break
    check(kind+' direct', t(f.st_mode) and not (getattr(f,'st_file_attributes',0)&1024),True)
else:print('PC local log located using metadata only. No log opened, no read, write or reservation.')
print('Station copy, authoritative byte match, true state, runtime and scoring NOT verified.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
