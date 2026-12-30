from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[9]
O=W.parents[4]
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
    import ast
    p={
     "C7686": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in",
      "ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675"
     ],
     "C7687": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in",
      "78410a407a47b889dfe518be60588171e27e6ec1dfcae5d0630354f0ab3735a6"
     ],
     "C7688": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in",
      "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
     ],
     "C7689": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in",
      "c10039e286ab34a68fef4442040a24f4295b19d013226ad550c86eedfe378a77"
     ],
     "C3201": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
      "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
     ],
     "C579": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/MODULES_29P.json",
      "f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff"
     ],
     "C5821": [
      "cl131_post_seed2_tools/tools/cl131/__init__.py",
      "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
     ],
     "C5822": [
      "cl131_post_seed2_tools/tools/cl131/common.py",
      "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
     ],
     "C5823": [
      "cl131_post_seed2_tools/tools/cl131/scoring.py",
      "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
     ],
     "C7165": [
      "cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py",
      "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
     ],
     "C411": [
      "cl131_post_seed2_tools/tools/cl131/native_rows.py",
      "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
     ],
     "C412": [
      "cl131_post_seed2_tools/tools/cl131/ledger.py",
      "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
     ],
     "C413": [
      "cl131_post_seed2_tools/tools/cl131/semantics.py",
      "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
     ],
     "C414": [
      "cl131_post_seed2_tools/tools/cl131/model_adapter.py",
      "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ],
     "C8462": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
      "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
     ],
     "C8514": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
      "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
     ],
     "C8517": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
      "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
     ],
     "C8820": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
      "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
     ],
     "C8821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
      "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
     ],
     "C3206": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
      "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
     ],
     "C6324": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
      "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
     ],
     "C5827": [
      "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
      "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
     ],
     "C4231": [
      "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
      "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
     ],
     "C5046": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
      "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ]
    }
    d={k:pin(T/n,h) for k,(n,h) in p.items()}
    for k in ['C3201','C8462','C4231','C5827','C6324']:
        for no,r in enumerate(d[k].decode('utf-8-sig').splitlines(),1):
            if (k=='C3201' and re.search('path|python|s06|s07|arm|runtime|gate|modules|^def ',r)) or (k=='C8462' and (no<28 or no>=144)) or (k in ('C5827','C4231','C6324') and re.search('purpose|minimum|02_s06|03_s07|04_s07|149_gate|h5py|seed|import.*gate|cl131',r) and ' | ' not in r):log(k,no,r[:360])
    log('package',d['C579'].decode()[:3200])
    log('opening control template',list(json.loads(d['C3206'])))
    for k in ('C7686','C7687','C7688','C7689'):
        v=json.loads(d[k])
        log(k,'worker keys',list(v))
        for i,r in enumerate(v['UNISSUED_SCRIPT'].splitlines(),1):
            if 'export PYTHONPATH=' in r or 'scoring_entries.py ' in r:log(k,i,r[:410])
    table={line.split()[1]:line.split()[0] for line in d['C5820'].decode().splitlines()}
    for k in ('C5821','C5822','C5823','C7165','C411','C412','C413','C414'):
        n=Path(p[k][0]).name
        eq('release member '+n,sha(d[k]),table['./tools/cl131/'+n])
        log('eight',k,n,'size',len(d[k]),'crlf',d[k].count(b'\r\n'),'lf',d[k].count(b'\n'))
    for k in ('C8514','C8517','C8820','C3201'):log(k,'text bytes',len(d[k]),'crlf',d[k].count(b'\r\n'))
    for k in ('C8514','C8517','C8820'):
        log('original',k,json.dumps(d[k].decode('utf8')))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
