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
     "C7654": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stdout.txt",
      "0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce"
     ],
     "C7656": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/meta.json",
      "96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc"
     ],
     "C7655": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stderr.txt",
      "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
     ],
     "C7598": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/LOCATE_CL131_29Q3.sh",
      "6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f"
     ],
     "C7607": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/HANDOFF_Q3.md",
      "178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1"
     ],
     "C7608": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/CLAIMS_HANDOFF_Q3.txt",
      "cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f"
     ],
     "C7574": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/STOP_CL131_FIVE_29Q.md",
      "1eafa3ebf883495be020ce11d91f70fc01e154d793b1e5a41ba4705fb6ce6753"
     ],
     "C7575": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/CLAIMS_STOP_CL131_FIVE_29Q.txt",
      "4d6d60790fa7e32778aa2d347daee21b68c99b1f43b7c1eef8f6e1f4c0ad9eeb"
     ],
     "C7635": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CL131_LOCATE_29Q3.md",
      "f94e8f28f7d412b3a8555f1d1dc8cec491fd67869b59f6ee0130b304ce01881c"
     ],
     "C7636": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL131_LOCATE_29Q3.txt",
      "79c187f4975bc31111c7c3d58276b9c6937a872d1fb1748641a38fdec9f6e53c"
     ],
     "C7175": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md",
      "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
     ],
     "C7176": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/CLAIMS_HANDOFF_29P.txt",
      "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
     ],
     "C7020": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
      "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
     ],
     "C7038": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
      "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
     ],
     "C7300": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
      "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
     ],
     "C9780": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/STOP_LOCATE_29Q3.md",
      "860ebb60509f127138b54ba32e7b61795513b3c6dc1eae7788c3bd7c99992f0e"
     ],
     "C9781": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/CLAIMS_STOP_LOCATE_29Q3.txt",
      "11d2f7e1a81e10b83cf4c8f3362e9244c56571c0189b674f938b2a75a6f6219b"
     ],
     "C9560": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md",
      "2eee80c13fe4db07847084229c66cd9dec32332cae47e4032a3cf1b2d1822688"
     ],
     "C9561": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/CLAIMS_HANDOFF_118_ASSEMBLY5_29Q.txt",
      "171e6c5fba64b58370aa08cd5ded5c618b8b8881c4f3d944d2f0e99510c55f40"
     ],
     "C9050": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
      "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
     ],
     "C9051": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt",
      "cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614"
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
     "C8517": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
      "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
     ],
     "C8820": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
      "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C4607": [
      "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
      "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
     ]
    }
    refs=[(7607,7608),(7574,7575),(7635,7636),(7175,7176),(7020,7038),(9780,9781),(9560,9561),(9050,9051),(6513,6514)]
    paired=set()
    for i,j in refs:
        k='C'+str(i)
        z='C'+str(j)
        s=pair(T/p[k][0],p[k][1],p[z][1])
        paired.update([k,z])
        for no,r in enumerate(s.splitlines(),1):
            if r.startswith('SUPERSEDED'):continue
            if ' | ' in r:
                if ' | sha | ' in r and re.search(r'cl149|cl131|numpy|h5py|python|runtime|source|current_o\.py|software_p\.py|29k|entry_|\.sh ',r,re.I):log(k,no,r)
            elif i in [7607,7175,9050,9560,6513] or re.search('12862|12861|73|h5py|Python|NumPy|解释器|08 原',r):log(k,no,r)
    for k,(n,h) in p.items():
        if k in paired:continue
        data=pin(T/n,h)
        if k in ('C7654','C7655','C7656'):log(k,repr(data))
        elif k in ['C8514','C8517','C8820','C8928','C4607','C7598','C7012','C7013']:
            for no,r in enumerate(data.decode('utf-8-sig').splitlines(),1):log(k,no,r)
    eq('Q3 stdout', (T/p['C7654'][0]).read_bytes(),b'MT241-Q3 STOP cache_build.py LENGTH\n')
    eq('Q3 error stream',(T/p['C7655'][0]).read_bytes(),b'')
    m=json.loads((T/p['C7656'][0]).read_bytes())
    eq('Q3 n rc request',(m['n'],m['rc'],m['request_sha256']),(12862,73,p['C7598'][1]))
    eq('Q3 streams',(m['stdout_sha256'],m['stderr_sha256']),(p['C7654'][1],p['C7655'][1]))
    log('bound',len(p),'adjacent',len(refs),'expected Q4 shared reasons and item two plus local prior handoffs and code only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
