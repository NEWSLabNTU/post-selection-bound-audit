"""P09_DEV_CG_29Q_SW01. Offline replay of the signed ordinary receipt contract only."""
import hashlib
import json
from pathlib import Path
import sys
import types

HERE = Path(__file__).resolve().parent
T5 = Path.cwd()
REC = HERE / 'records'
pins = [[7890,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt","074234119aa11995d220aaf06d162430c565545962967b3083eae181b97ea085"],[7891,"cl_mainline_coord_resume_20261226/takeover/P09_CG_HOST_INSTALL_29Q_r3.md","82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8"],[7014,"cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],[7012,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],[7013,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],[7234,"cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],[7235,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt","ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"],[7300,"cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],[7613,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/HANDOFF_HOST_29Q3.md","85ff0816fe7a3cadd4bbf56a72e2385cdd6120afcd073210e7fb5c7c7f28ba71"],[7614,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/CLAIMS_HANDOFF_HOST_29Q3.txt","4ad5ebde3820ce5f607130c5237240e7c7f8cbcda5f4e1b1e0ad6e50651fba68"],[7189,"cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],[7646,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/ACCESS_A.txt","5b003895816db153180282b618afc78674f3335c393c6496a5adbbc3044af992"],[7615,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/PORT_HOST_Q3.txt","dc213393ad1c680ddebfecedfba3343befcf550cc55e7b5b791c1dfc108a8828"],[7285,"cl_mainline_coord_resume_20261226/takeover/records/admin_29q01.txt","189a71123b7efca9d2dfb84c7c097563fdb5233243325cb3c68b6a22212111bf"],[7630,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/install_only_q2.sh","4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565"],[7631,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],[7632,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json","47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542"],[7892,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json","48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e"],[7893,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt","077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"],[7894,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],[7895,"cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/request.txt","fd7091531a143f89f9ca8b6ff0e77207352b7ba3072b1e12c8945a3034b9c6b4"],[7896,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/HANDOFF_A_29Q4.md","2ea7eb51dd436c07756969ebb41b404204cc0242ee8d0cf1a077946c7d44a06a"],[7897,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_A_29Q4.txt","052a463e6f658f7604df6b477ad2b33883c5d8b86a3ca2faa984fed3bb409264"],[6405,"cl958_reviewer_tools_v6/r3/gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],[7817,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/ordinary_a.py","a44e4b601bd4cc4773638df2fb364956687645ef5f03830cc8561971fe25c52e"],[7819,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/PLAN_A.tsv","76083eaccd88f2fe891eac0b18115566e6103b3c84b04239ebb1b93dd03d1148"],[7820,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/records/ordinary_a.txt","01e51067b3752f525bf314c322fa6384764b06ddbfff00e43085080988931805"],[7821,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/records/ordinary_a_rc.txt","afd5294960b22e4b8e99e94df51050f52b1e84f73f67d6008fb0d6c376126d41"]]
files = {}
def sha(b):
    return hashlib.sha256(b).hexdigest()

def check(k, observed, expected):
    print(k, 'observed', observed, 'expected', expected, flush=True)
    if observed != expected:
        raise ValueError(k)

check('tool',sha(Path(__file__).read_bytes()),sys.argv[1])
check('local evidence arguments',len(sys.argv[2:4]),2)
for name, pin in zip(('foreground.json','preflight.txt'), sys.argv[2:4]):
    check(name,sha((REC/name).read_bytes()),pin)
raw = json.loads((REC/'foreground.json').read_bytes())
pre = (REC/'preflight.txt').read_text(encoding='utf8')
for number, name, pin in pins:
    data = (T5/name).read_bytes()
    check('C'+str(number)+' '+Path(name).name,sha(data),pin)
    files[number] = data
    if number in (7890,7891,7896,7897,7817) or 7000<=number<7700:
        check('pre C'+str(number),pin+' T5\\'+str(Path(name)) in pre, True)

for paper, receipt in ((7891,7890),(7613,7614),(7234,7235),(7896,7897)):
    lines=files[receipt].decode('utf-8-sig').splitlines()
    check('filled C'+str(paper),'draft sha256 after fill: '+sha(files[paper]) in lines,True)
    check('gate C'+str(receipt),lines[-1],'RESULT: PASS')
order=files[7891].decode('utf-8-sig').splitlines()
check('named pins in order',sum(1 for row in order if ' | sha | ' in row or ' | exec | ' in row),15)
command = files[7615].decode('utf-8-sig').splitlines()[3]
check('command in order', [x for x in order if x.startswith('python -B ')],[command])
check('called',raw['invocation'],command)
check('returned',raw['result']['exit_code'],0)
check('original bytes',len(files[7630]),118575)
ordinary=types.ModuleType('ordinary_a')
exec(compile(files[7817],'ordinary_a.py','exec'),vars(ordinary))
path = next(name for n,name,h in pins if n==7630)
check('original invocation',ordinary.request(files[7189],command,str(T5/path),files[7630]),sha(files[7630]))
r = ordinary.receipt(number=12863,outer_rc=raw['result']['exit_code'],script=files[7630],
                     local_request=files[7895],meta=files[7892],stdout=files[7893],stderr=files[7894])
meta = ordinary.parse(files[7892])
frame = ordinary.parse(files[7893])
check('real rc',meta['rc'],0)
check('stderr bytes',len(files[7894]),0)
check('wire request',meta['request_sha256'],sha(files[7630]))
check('stdout',meta['stdout_sha256'],sha(files[7893]))
check('stderr',meta['stderr_sha256'],sha(files[7894]))
check('local request type','LF' if files[7895]==files[7630] else 'CRLF',
      'LF' if b'\r' not in files[7895] else 'CRLF')
print('local log SHA256',sha(files[7895]),'lines',len(files[7895].splitlines()))
for name, want in ordinary.expected(r['root'],r['code']).items():
    if name in ('root','code'):
        print(name, 'observed',frame[name],'expected device 2065, positive distinct inode excluding parent')
    else:
        check('frame '+name,frame[name],want)
check('manifest binding',frame['manifest'],sha(files[7632]))
check('host binding',json.loads(files[7632])['modules'][0],['host_q2.py',len(files[7631]),sha(files[7631])])
check('outer stdout plus footer',raw['result']['output'].splitlines(),
      [files[7893].decode('ascii').rstrip('\n'),'','[ssh_log] #12863 host=10.4.42.241 rc=0'])
check('tool after',sha(Path(__file__).read_bytes()),sys.argv[1])
print(json.dumps(r,sort_keys=True))
print('PASS SW01 12863 SOFTWARE_ONLY. No live request by this verifier.')
