from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    ds={"C9062":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/DUTY_MTR_06_30K.md","65725e91e828f78e3d416b69fc40f76de6a1cbaf5e28ee9c48ccd265648f99a8"],"C9063":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/duty_30k/CLAIMS_DUTY_MTR_06_30K.txt","d1128be75ce569aca57544b63cee5678e406c5c92b831be8d662adeeb7386c64"],"C9059":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_GATE_30J.md","a70255458f6eb6a0efadda422fe6c26c7de5f8ad7a559e25c186d7933884905e"],"C9060":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CALL_GATE_ENTRY_J.txt","2ec153bce20bf2f95cf3196830b77f27ec384fb36b3f7fc8c1e7e65cb1395b6d"],"C9061":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_GATE_30J.txt","71d1ff55ee9a752ebdc30d00858ebf66bb8d71b0a0469f5f322b80a51b1e5966"],"C9070":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"C9043":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"C9044":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt","1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"],"C9068":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py","a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"],"C9012":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"C9014":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py","48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"],"C8912":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C8867":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"C8903":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C8904":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C8928":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"C8929":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"C9045":["cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py","afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a"],"C5028":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/mandate_g.txt","2bd6ac6b3468c275abce2876895e134df47699d92c1723a32623191013125b46"],"C5047":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md","b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f"],"C5048":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt","533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C6124":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py","1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd"],"C6717":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in","2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"],"C6729":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/owner_offline_j.txt","31aa349061f6fd12495179f63352378f83c53738ab4931389a544e89b287ed67"],"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"]}
    log('DRAFT ONLY sources_issue_k.py never run. C8928 in this ORDER is P06_AUTH_30J, original local alias C6720. Use the ORDER path and digest, no NumPy check.')
    for i,j in [(9062,9063),(9059,9061),(9043,9044),(8903,8904),(8928,8929),(5047,5048)]:
        p,h=ds['C'+str(i)]
        pair(T/p,h,ds['C'+str(j)][1])
    log('SCOPE designated ordinary source/docs only. Prior example for mechanics only. No original user approval, log, data, private or operational package reads.')
    for k,(p,h) in ds.items():
        raw=pin(T/p,h)
        lines=raw.decode('utf-8-sig').splitlines()
        log('SOURCE',k,len(lines))
        for n,line in enumerate(lines,1):
            if line.startswith(('SUPERSEDED-OK',chr(96)*3)):break
            if k in ('C9062','C9059','C9060','C8912') or (k=='C9070' and re.search(r'用途|保管|贴签|访问|签发|最低可用性|审批|批准',line)) or (k in ('C9012','C9014','C9045','C5013','C6124','C9068') and re.search(r'^(?:def |class |"""|#)|approved_gate_ref|authorization|custodian|register|purpose|permit|minimum_usability|issue_',line)) or (k in ('C8928','C8903','C8867','C9043','C5047','C5028') and re.search('保管|签发|受托|授权',line)):
                log('SRC',k,n,line[:1200])
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
