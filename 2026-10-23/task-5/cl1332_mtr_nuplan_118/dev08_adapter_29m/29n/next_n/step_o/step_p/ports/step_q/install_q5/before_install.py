from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    import zipfile,io,datetime
    p={
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C7668": [
      "cl_mainline_coord_resume_20261226/takeover/P06_RELEASE_ISOLATED_29Q4.md",
      "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
     ],
     "C7669": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
      "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
     ],
     "C7654": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stdout.txt",
      "0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce"
     ],
     "C7655": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stderr.txt",
      "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
     ],
     "C7656": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/meta.json",
      "96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc"
     ],
     "C7708": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PACK_READY_4.md",
      "1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408"
     ],
     "C7709": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PACK_READY_4.txt",
      "b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e"
     ],
     "C7695": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh",
      "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7701": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt",
      "be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b"
     ],
     "C7700": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json",
      "711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e"
     ],
     "C7720": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip",
      "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
     ],
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C7721": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/readback_4.py",
      "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
     ],
     "C7719": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CONTACT_4.json",
      "9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14"
     ],
     "C7722": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/EXPECTED_4.txt",
      "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
     ]
    }
    eq('bound files',len(p),22)
    b={k:pin(T/f,h) for k,(f,h) in p.items()}
    for m,n in [('C7668','C7669'),('C7708','C7709')]:pair(T/p[m][0],p[m][1],p[n][1])
    eq('old stop only',json.loads(b['C7656'])['rc'],73)
    eq('prior sample original',json.loads(b['C7700'])['stdout_sha256'],sha(b['C7701']))
    eq('original request',json.loads(b['C7700'])['request_sha256'],sha(b['C7106']))
    eq('LF',b'\r' not in b['C7695'] and b['C7695'].endswith(b'\n'),True)
    for k in ['C7708','C7696','C7697','C7722','C7695']:
        for i,row in enumerate(b[k].decode('utf-8-sig').splitlines(),1):
            if k=='C7708' and row.startswith('```claims'):break
            log(k,i,row if len(row)<2200 else (row[:140],len(row),sha(row.encode())))
    with zipfile.ZipFile(io.BytesIO(b['C7720'])) as z:
        eq('members',len(z.namelist()),8)
        for nm in z.namelist():
            data=z.read(nm)
            log('member',nm,len(data),sha(data))
    log('command script',T/p['C7695'][0])
    log('Taipei now',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat())
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
