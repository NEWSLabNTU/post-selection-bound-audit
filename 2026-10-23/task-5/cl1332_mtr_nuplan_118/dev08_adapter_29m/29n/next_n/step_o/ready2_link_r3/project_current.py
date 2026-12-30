from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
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
    # Static PC projection only. No imports or execution of input software.
    sources={
      "C8400": [
        "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
        "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
      ],
      "C8401": [
        "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
        "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
      ],
      "C8700": [
        "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
        "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
      ],
      "C8701": [
        "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
        "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
      ],
      "C8917": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/STOP_LINK06_R3.md",
        "f0d7065df940add418b1b18521294e6584752dd06851611948f96ba283ff8998"
      ],
      "C8918": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/CLAIMS_STOP_LINK06_R3.txt",
        "077ddc6bedbfe51f82063ca9afddfc37973d486ca2c1ba9cdd55ab8a2f4a4b1d"
      ],
      "C8919": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/PLAN_LINK06.md",
        "487d891870af7149c46343aa938f3d28ebbceca7c4041606b4dff1922f268647"
      ],
      "C8920": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/CLAIMS_PLAN_LINK06.txt",
        "e8eb54f80ccb421f1081d60d4bc8c1f218169f3516f2eacdd6d33154ab9b63cb"
      ],
      "C8921": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/terminal_link.txt",
        "4167aeeece1f28a8e70f5909ea68bd7fc52ae8e4b3b6dbf55ce21931fbd670f3"
      ],
      "C8922": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/accept_link06.txt",
        "39879ad05dd927ba9a78ffa72b0b12b210294a624420e8e7387fabad9d2f36ec"
      ],
      "C8923": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/worker_link.diff",
        "e19a9b2a644b8b4b2e53e00f6abed53a326ad40e68388e1c16a6a0679b13422a"
      ],
      "C8916": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/accept_link06.py",
        "c6ff99492f97600feaf959b4c3883d090c9e40ccdb4288eb7cad4b8b6abfe44f"
      ],
      "C6513": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
        "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
      ],
      "C6514": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt",
        "75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3"
      ],
      "C8514": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
        "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
      ],
      "C8523": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/CURRENT_O.in.json",
        "931b3acecbae0efc70cf11ea3b5b58ef9be3c55fd3dcef7788d9163bda70b0ae"
      ],
      "C6515": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
        "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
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
      "C5832": [
        "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
        "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
      ],
      "C5878": [
        "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
        "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
      ],
      "C5934": [
        "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
        "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
      ],
      "C5827": [
        "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
        "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
      ],
      "C5820": [
        "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
        "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
      ],
      "C6804": [
        "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
        "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
      ],
      "C6328": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
        "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
      ],
      "C6329": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt",
        "239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088"
      ],
      "C5597": [
        "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
        "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
      ],
      "C8820": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
        "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
      ],
      "C8821": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
        "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
      ],
      "C8822": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json",
        "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
      ],
      "C8804": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/basis_live.txt",
        "06b0c635b8b632f0c588dc4ffd90dc689372df361e77f0155556e4c9c510a0bb"
      ],
      "C6409": [
        "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
        "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
      ],
      "C6411": [
        "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py",
        "2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066"
      ],
      "C5180": [
        "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
        "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
      ]
    }
    raw={}
    for k,(name,h) in sources.items():
        raw[k]=pin(T/name,h)
    for doc,receipt in [('C8400','C8401'),('C8700','C8701'),('C8917','C8918'),('C8919','C8920'),('C6513','C6514'),('C6328','C6329')]:
        rows=raw[receipt].decode('utf-8-sig').splitlines()
        eq('last '+receipt,rows[-1],'RESULT: PASS')
        eq('recorded '+doc,[line for line in rows if line.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw[doc])])
    eq('test process',json.loads(raw['C8921'])['exit_code'],0)
    eq('test receipt',raw['C8922'].decode().splitlines()[-1],'RESULT: PASS')
    def line(k,n):
        return raw[k].decode('utf-8-sig').splitlines()[n-1]
    def quote(n):
        return line('C4416',n).split("'")[1]
    def declared(n):
        h,=re.findall('[0-9a-f]{64}',line('C4416',n))
        return h
    def canonical(x):
        return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=False)+'\n').encode()
    def delta(b):
        obj=json.loads(b)
        if obj['documents']['numpy']!=sha(raw['C4416']):return 'source'
        obj['documents']['numpy']=None
        return 'one role' if canonical(obj)==raw['C8523'] else 'extra changes'
    obj=json.loads(raw['C8523'])
    rt=obj['runtime']
    lock=raw['C4416'].decode()
    eq('prior role',obj['documents']['numpy'],None)
    eq('historic executable anchor',rt['python']['sha256'],declared(19))
    eq('historic alias',obj['alias'],quote(18))
    eq('intended path',rt['python']['path'],json.loads(raw['C4063'])['python_path'])
    eq('host',rt['host'],quote(60))
    eq('numpy version',rt['versions']['numpy'],quote(68))
    eq('numpy entrance',rt['modules']['numpy']['sha256'],declared(45))
    eq('numpy extension',obj['native']['numpy._core._multiarray_umath']['sha256'],declared(46))
    log('historic source only, CPython patch mentions',re.findall(r'\b3\.10\.\d+\b',lock),'h5py mentions',lock.lower().count('h5py'))
    log('historical import-only line',line('C4416',92))
    log('site selector only',line('C6409',43),line('C6409',44))
    log('current native role requirement',line('C8514',91))
    log('CL131 gate references',[x.split()[-1] for x in raw['C5820'].decode('utf-8-sig').splitlines() if 'gate' in x])
    # The existing independently fixed software file is the proposed NumPy document.
    # It is not authenticated by this projection, and the unfilled roles stay unfilled.
    obj['documents']['numpy']=sha(raw['C4416'])
    candidate=canonical(obj)
    eq('positive projection',delta(candidate),'one role')
    bad=json.loads(candidate)
    bad['documents']['numpy']=rt['modules']['numpy']['sha256']
    eq('wrong document single field',delta(canonical(bad)),'source')
    put(Z/'CURRENT_O_NUMPY.in.json',candidate)
    log('changed documents.numpy only',obj['documents']['numpy'],'original',sources['C4416'][0])
    log('unfilled roles',sorted(k for k,v in obj['documents'].items() if v is None))
    log('missing versions',sorted(k for k,v in rt['versions'].items() if v is None))
    log('missing modules',sorted(k for k,v in rt['modules'].items() if v['sha256'] is None))
    log('missing extensions',sorted(k for k,v in obj['native'].items() if v is None))
    log('peer, deployment, imports and history',obj['peer'],obj['deployment'],obj['imports'],obj['history'])
    log('NO SIGNATURE, NO DEPLOYMENT OR LOAD, NO PEER INFERENCE')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
