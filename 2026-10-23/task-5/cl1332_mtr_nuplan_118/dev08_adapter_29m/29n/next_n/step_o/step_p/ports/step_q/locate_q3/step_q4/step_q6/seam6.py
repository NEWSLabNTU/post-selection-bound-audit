from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    files={
     "C8517": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
      "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
     ],
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C9819": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/WORKER_LINK_Q4.in.json",
      "7a3d5b3aae41a1f5d7ad573959aedc22f4f35efe74adf4dad4f10b68e07df353"
     ],
     "C9815": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py",
      "b16384d3cf33bbef7d4f18c772c9708ef9aeb26e3dca4bb79fcf7f7d627cd382"
     ],
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9813": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
      "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
     ],
     "C9812": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/current_q4.py",
      "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C9826": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/accept_paths_iso.py",
      "4a992f8b43553c42ba3f750e2f31c96dd5ee151bd4504186e2967089b8fe931d"
     ],
     "C6611": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/accept_posix6.py",
      "e749df8b8406baac6faa41cb831c1be9e6f28908610c072304518ef986812fce"
     ],
     "C6612": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/PLAN_POSIX_29Q6.md",
      "8b851d94135d829daa825a12e50b838ff72700527b9f5e23034598ee30ae6931"
     ],
     "C6613": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_PLAN_POSIX_29Q6.txt",
      "c04a7725c9a14fede2b38d9bf831562645bcfdeab02b67750ad5bdb6ee621992"
     ],
     "C6615": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/accept_posix6.txt",
      "cc11233d5f68d2d67dbee52ded79298ac49550ac9d55b63062ee2fbb82455d78"
     ],
     "C6604": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/ENTRY_CONTACT_5.json",
      "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
     ],
     "C7818": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/software_5.py",
      "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
     ],
     "C7814": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md",
      "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
     ],
     "C7815": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt",
      "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
     ],
     "C8114": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/receive_install.txt",
      "ebe3e821341738bf416f032c73812a9cd45e39569acd4df58cc8983165e3b348"
     ],
     "C8117": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stdout.txt",
      "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
     ],
     "C3201": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
      "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
     ],
     "C8514": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
      "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
     ],
     "C8462": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
      "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
     ],
     "C5046": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
      "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
     ],
     "C4416": [
      "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
      "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
     ],
     "C4063": [
      "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
      "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
     ],
     "C7695": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh",
      "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
     ],
     "C7720": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip",
      "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
     ]
    }
    data={k:pin(T/n,h) for k,(n,h) in files.items()}
    for k in ('C8517','C7696','C9819'):
        for i,line in enumerate(data[k].decode('utf-8-sig').splitlines(),1):log(k,i,line)
    for k in ('C9814','C9815','C9813','C9812','C3201','C8462','C6611'):
        for i,line in enumerate(data[k].decode('utf-8-sig').splitlines(),1):
            if any(w in line.strip() for w in ('def ','class ','exec(','__main__','publish(','arm(','prepare(','Entry4','before_write','ENTRY_BEFORE_CLI_29O','cli','__loader__','native object','env_pin','LOADER','reviewed_before_entry','keeper.','write_once(')):log(k,i,line)
    t=json.loads(data['C6604'])
    for k,ck in [('installer_sha256','C7695'),('prior_entry_sha256','C8517'),('companion_code_sha256','C7818'),('release_sha256','C7696'),('prior_review_sha256','C8514')]:eq(k,t[k],sha(data[ck]))
    for k,ck in [('three','C7697'),('admin','C5046'),('historic','C4416'),('inner','C4063')]:eq(k,t['proposed_fixed'][k],sha(data[ck]))
    eq('contact auth',t['authorization'],False)
    eq('static evidence reference',sha(data['C8117']) in data['C7814'].decode('utf-8-sig').splitlines()[13],True)
    eq('original plan recorded',data['C6613'].decode('utf-8-sig').splitlines()[1].split()[-1],sha(data['C6612']))
    eq('fixture count',data['C6615'].decode().splitlines()[165],'SUMMARY positive/negative [17, 47] raw bindings 23 synthetic runtime only')
    log('SUMMARY contact fields and previous result receipt anchored',len(files))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
