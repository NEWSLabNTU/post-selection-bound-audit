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
    from datetime import datetime
    p={
     "C7695": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh",
      "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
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
     "C8112": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/issued_install.json",
      "67c6557db4296205b7c8cf3b8dd9810db276d5574f0394edce34fe7ca5bb3283"
     ]
    }
    trusted={k:pin(T/x,h) for k,(x,h) in p.items()}
    receipt=json.loads(trusted['C8112'])
    eq('request command',receipt['cmd'],"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "+str(T/p['C7695'][0])+" --timeout 90")
    eq('wrapper return',receipt['exit_code'],0)
    folder=T/'cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241'
    files={}
    for n in ('meta.json','request.txt','stdout.txt','stderr.txt'):
        path=folder/n
        eq(str(path)+' exists',path.is_file(),True)
        b=path.read_bytes()
        log('ORIGINAL',n,'SHA',sha(b),'lines',len(b.splitlines()),'bytes',len(b))
        files[n]=b
    meta=json.loads(files['meta.json'])
    req=trusted['C7695']
    outp,err=files['stdout.txt'],files['stderr.txt']
    eq('request copy CRLF exact',files['request.txt'],req.replace(b'\n',b'\r\n')) if files['request.txt']!=req.replace(b'\n',b'\r\n') else eq('request copy CRLF SHA',sha(files['request.txt']),sha(req.replace(b'\n',b'\r\n')))
    eq('LF original SHA',meta['request_sha256'],sha(req))
    eq('outer stream SHA',sha(outp),meta['stdout_sha256'])
    eq('error stream SHA',sha(err),meta['stderr_sha256'])
    eq('error bytes',len(err),0)
    eq('host',meta['host'],'10.4.42.241')
    eq('original number',meta['n'],12867)
    eq('actual ssh return',meta['rc'],0)
    eq('terminal LF view',receipt['output'].replace('\r\n','\n'),outp.decode()+'\n[ssh_log] #12867 host=10.4.42.241 rc=0\n')
    log('metadata observed',meta)
    a,b=map(datetime.fromisoformat,(meta['start'],meta['end']))
    eq('ordered and after order',datetime.fromisoformat('2026-12-29T23:11:00+08:00')<=a<=b<datetime.fromisoformat('2026-12-30T00:11:00+08:00'),True)
    eq('full exact including line endings',outp,trusted['C7722'])
    eq('frame line count',len(outp.splitlines()),11)
    import zipfile,io
    h={"__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","cache_build.py":"fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2","native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"}
    with zipfile.ZipFile(io.BytesIO(trusted['C7720'])) as z:
        for n,row in zip(h,outp.splitlines()[2:-1]):
            raw=z.read('cl131/'+n)
            eq('bytes '+n,sha(raw),h[n])
            eq('observed row '+n,row,('%s %d %s'%(n,len(raw),h[n])).encode())
    for k,(x,d) in p.items():eq('post '+k,sha((T/x).read_bytes()),d)
    log('STATIC ONLY 8 of 8. No proof of import, authorization or score.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
