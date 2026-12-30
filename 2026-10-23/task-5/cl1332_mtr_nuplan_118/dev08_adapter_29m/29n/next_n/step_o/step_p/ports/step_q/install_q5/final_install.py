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
    import base64,datetime,io,zipfile
    p={
     "C8100": [
      "cl_mainline_coord_resume_20261226/takeover/P06_8_INSTALL_29Q5_r3.md",
      "8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329"
     ],
     "C8101": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_8_INSTALL_29Q5_r3.txt",
      "c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e"
     ],
     "C8106": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PLAN_PACK4.md",
      "c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c"
     ],
     "C8107": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PLAN_PACK4.txt",
      "147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd"
     ],
     "C8108": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/verify_4.py",
      "191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c"
     ],
     "C8109": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/records/verify4.txt",
      "b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba"
     ],
     "C7695": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh",
      "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
     ],
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7720": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip",
      "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
     ],
     "C7722": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/EXPECTED_4.txt",
      "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7701": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt",
      "be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b"
     ],
     "C9809": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/release_sources.txt",
      "670459c0051d8fe997908ee2863c3227645b09cda0a72fb30f1e06f4edec5a93"
     ]
    }
    v={k:pin(T/f,h) for k,(f,h) in p.items()}
    pair(T/p['C8106'][0],p['C8106'][1],p['C8107'][1])
    for key in ('C8106','C8109'):
        for i,s in enumerate(v[key].decode('utf-8-sig').splitlines(),1):
            if s.startswith('```claims'):break
            if not s.startswith('SUPERSEDED-OK'):log(key,i,s[:260])
    h={"__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","cache_build.py":"fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2","native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"}
    req=v['C7695']
    eq('help',req.splitlines()[0],b'nvidia-smi --help >/dev/null || exit 70')
    eq('embedded archive',sha(base64.b64decode(b''.join(re.findall(rb'^    b"([A-Za-z0-9+/=]+)"$',req,re.M)),validate=True)),sha(v['C7720']))
    data=zipfile.ZipFile(io.BytesIO(v['C7720']))
    eq('approved archive order',data.namelist(),['cl131/'+n for n in h])
    expect=['MT241-Q4 STATIC8 '+sha(v['C7696'])+' '+sha(v['C7720']),'/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01/cl131']
    for name,d in h.items():
        b=data.read('cl131/'+name)
        eq('approved independent '+name,sha(b),d)
        eq('local release '+name,('release member '+name+' observed= '+d+' expected= '+d).encode() in v['C9809'],True)
        expect.append('%s %d %s'%(name,len(b),d))
    eq('expected complete bytes',('\n'.join(expect+['END MT241-Q4',''])).encode(),v['C7722'])
    home=json.loads(v['C7701'])['frame']['home']
    eq('dispatch reserve 4MiB 32 inodes against prior visible sample only',home['free_bytes']>=4*2**20 and home['free_inodes']>=32,True)
    log('book pending 4194304 32 on prior home for this issue only; no external quota claim')
    root=T/p['C7189'][0]
    names=sorted(int(a.name.split('_')[0]) for a in (root.parent/'ssh_log').iterdir() if a.is_dir() and a.name.split('_')[0].isdigit())
    log('only latest numbers',names[-6:],'expected new, no opening other logs')
    log('Taipei',datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),'expected within 1h after assignment')
    for k in ('C7189','C7695','C8100','C8101'):eq('final '+k,sha((T/p[k][0]).read_bytes()),p[k][1])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
