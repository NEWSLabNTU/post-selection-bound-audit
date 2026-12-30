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
    dispatch=pair(H/'DIRECT_30E.md','a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7','40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d')
    source={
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
  "C8310": [
    "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
    "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
  ],
  "C8311": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
    "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
  ],
  "C8300": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md",
    "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
  ],
  "C8301": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt",
    "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
  ],
  "C8223": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt",
    "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
  ],
  "C8224": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json",
    "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
  ],
  "C8308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md",
    "feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f"
  ],
  "C8309": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CLAIMS_HANDOFF_PREOPEN_30B.txt",
    "3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092"
  ]
}
    for k,(x,h) in source.items():
        eq('bound '+k, k+' | sha | T5\\'+x.replace('/','\\')+' | '+h in dispatch, True)
    v={k:pin(T/x,h) for k,(x,h) in source.items()}
    eq('original documents',len(v),12)
    for main,claims in (('C8310','C8311'),('C8300','C8301'),('C8308','C8309')):
        pair(T/source[main][0],source[main][1],source[claims][1])
    extra={
  "C610": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
    "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
  ],
  "C4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ],
  "C4810": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
    "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
  ],
  "C4811": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
    "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
  ],
  "C9813": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
    "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
  ],
  "C7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ],
  "C9660": [
    "cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md",
    "7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d"
  ],
  "C9661": [
    "cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt",
    "d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3"
  ],
  "C8928": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
    "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
  ],
  "C6324": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
    "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
  ]
}
    p={k:pin(T/x,h) for k,(x,h) in extra.items()}
    eq('local sources',len(p),10)
    for k in ('C8310','C8300','C8308','C7930','C9660','C9813','C4810','C4811','C610','C4416'):
        for i,s in enumerate((v if k in v else p)[k].decode('utf-8-sig').splitlines(),1):
            if s.startswith('```claims'):break
            if k=='C9660' and i not in range(22,28):continue
            if k=='C610' and i not in range(11,16):continue
            if k=='C4416' and i not in (18,19):continue
            if k=='C9813' and not 73<=i<=106:continue
            if k=='C4810' and (i>70 or 'h5py' in s):continue
            if k=='C4811' and not (17<=i<=30 or 50<=i<=67):continue
            if k in ('C8310','C8300','C8308','C7930') and not any(z in s for z in ('解释器','发行','N10','构建','锁定','CPython')):continue
            log(k,i,s)
    o=json.loads(v['C8223'])
    log('original top-level field names',list(o))
    log('identity fields only',{k:t for k,t in o.items() if k not in ('h5py','extensions') and type(t) in (int,str,bool)})
    m=json.loads(v['C8224'])
    eq('original issue',m['n'],12875)
    eq('original stdout',sha(v['C8223']),m['stdout_sha256'])
    eq('original status',m['rc'],0)
    log('SCOPE no access to station or new research data. No new N10 search. No package download.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
