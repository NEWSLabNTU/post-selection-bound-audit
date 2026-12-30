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
    import io,base64,ast,stat,builtins
    from types import SimpleNamespace as N
    from datetime import datetime,timedelta,timezone
    pair(W/'PLAN_ENV149.md',sys.argv[2],sys.argv[3])
    p={
     "C3200": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CL149_INSTALL_30A.md",
      "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
     ],
     "C3201": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL149_INSTALL_30A.txt",
      "23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d"
     ],
     "C3205": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/review_149a.txt",
      "b00f26cd414fa280d741f6ec6ba5972bbbeb40d19b8e7c73fd69504661b46112"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C873": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/PLAN_LINK7.md",
      "561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d"
     ],
     "C876": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify_7.txt",
      "bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1"
     ],
     "C877": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INSTALL_CL149_7.sh",
      "6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e"
     ],
     "C878": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/EXPECTED_7.txt",
      "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
     ],
     "C7936": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
      "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
     ],
     "C7937": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
      "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
     ],
     "C897": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json",
      "0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"
     ]
    }
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('T5',Path.cwd(),T)
    eq('bound command','python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+str(T/p['C877'][0])+' --timeout 90',r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh --timeout 90")
    pair(T/p['C3200'][0],p['C3200'][1],p['C3201'][1])
    req=f['C877']
    out=f['C878']
    eq('LF literal',b'\r' not in req,True)
    eq('source readback length',len(f['C7936']),8172)
    eq('release and source in reply',out.splitlines()[0:4:2],[b'MT241-Q7 STATIC1 '+sha(f['C7937']).encode(),b'cl149_gate.py 8172 '+sha(f['C7936']).encode()])
    eq('origin synthetic first',f['C876'].decode().splitlines()[-1],'PASS PC 07 synthetic only')
    eq('pinned rehearsal unchanged', f['C876'].decode().splitlines()[0],f['C876'].decode().splitlines()[142])
    eq('origin payload rehearsal',f['C876'].decode().splitlines()[91],'payload only observed= True expected= True')
    eq('PC handoff first',f['C3205'].decode().splitlines()[-1],'RESULT: PASS')
    start=datetime.fromisoformat('2026-12-30T10:39:41.486+08:00')
    zone=timezone(timedelta(hours=8))
    stop=start+timedelta(hours=1)
    b=pin(Z/'issued_149a.json',sys.argv[4])
    terminal=json.loads(b)
    eq('one wrapper command',terminal['cmd'],r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh --timeout 90")
    eq('external return',terminal['exit_code'],0)
    number=12874
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%s_10.4.42.241'%number)
    raw={}
    for n in ('meta.json','request.txt','stdout.txt','stderr.txt'):
        eq(n+' present',(folder/n).is_file(),True)
        buf=(folder/n).read_bytes()
        log('ORIGINAL',n,'SHA',sha(buf),'lines',len(buf.splitlines()),'bytes',len(buf))
        raw[n]=buf
    meta=json.loads(raw['meta.json'])
    log('METADATA',meta)
    eq('metadata columns',sorted(meta),sorted(['n','start','end','host','rc','request_sha256','stdout_sha256','stderr_sha256']))
    eq('host',meta['host'],'10.4.42.241')
    eq('new number',meta['n'],number)
    eq('inner return',meta['rc'],0)
    eq('receipt window',start<=datetime.fromisoformat(meta['start'])<=datetime.fromisoformat(meta['end'])<stop,True)
    eq('LF sent',meta['request_sha256'],sha(req))
    eq('Windows copy',sha(raw['request.txt']),sha(req.replace(b'\n',b'\r\n')))
    eq('out digest',sha(raw['stdout.txt']),meta['stdout_sha256'])
    eq('err digest',sha(raw['stderr.txt']),meta['stderr_sha256'])
    eq('stderr exactly empty',raw['stderr.txt'],b'')
    eq('stdout original expected bytes',raw['stdout.txt'],out)
    eq('terminal including suffix',terminal['output'].replace('\r\n','\n'),out.decode()+'\n[ssh_log] #12874 host=10.4.42.241 rc=0\n')
    for k in ('C7189','C877','C878','C7936','C7937'):
        eq('post '+k,sha((T/p[k][0]).read_bytes()),p[k][1])
    log('SUMMARY 12874 241 CL149 one leaf. Environmental receipt only. No activation. Independent readback by version owner.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
