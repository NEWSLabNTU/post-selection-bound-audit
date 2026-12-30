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
    sources={
     "C6804": [
      "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
      "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
     ],
     "C6409": [
      "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
      "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
     ],
     "C4806": [
      "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt",
      "283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1"
     ],
     "C6324": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
      "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
     ],
     "C6328": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
      "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
     ],
     "C6329": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt",
      "239b84ddcbd5ce6d6bdf52154c9598f71f6d830e17e3a329ecf6f95a1a6ff088"
     ],
     "C4416": [
      "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
      "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C9813": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
      "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
     ],
     "C6618": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py",
      "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
     ],
     "C6619": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py",
      "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
     ],
     "C8517": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
      "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
     ],
     "C610": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
      "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
     ],
     "C7607": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/HANDOFF_Q3.md",
      "178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1"
     ],
     "C9660": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md",
      "7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d"
     ],
     "C9661": [
      "cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt",
      "d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3"
     ],
     "C3895": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ]
    }
    items={}
    for k,(rel,h) in sources.items():
        if k in ('C6329','C9661'):continue
        if k in ('C6328','C9660'):
            s=pair(T/rel,h,sources['C'+str(int(k[1:])+1)][1])
        else:s=pin(T/rel,h).decode('utf-8-sig')
        items[k]=s
        for i,row in enumerate(s.splitlines(),1):
            if row.startswith('SUPERSEDED-OK') or row.startswith('```claims'):break
            if k=='C4806' and not (('h5py' in row or 'python' in row or 'header' in row or 'RECORD' in row) and len(row)<700 or 100<=i<=109):continue
            if k=='C6324' and i>31:continue
            if k=='C3895' and not any(x in row for x in ('request','stdout','meta','stderr','host','ssh_log','return ','time','write_','rc')):continue
            if k=='C610' and not 10<=i<=17:continue
            if k=='C4416' and i not in (6,18,19,41):continue
            if k=='C8928':continue
            if k=='C7607' and not 38<=i<=43:continue
            if k=='C9660' and not 19<=i<=29:continue
            if k=='C6328' and not 9<=i<=14:continue
            if k=='C6804' and not 12<=i<=19:continue
            if k=='C6409' and not 1<=i<=14 and not 44<=i<=54 and not 133<=i<=162:continue
            if k in ('C9813','C6618','C6619','C8517') and not any(x in row for x in ('def ','build(','native','__version__','project','alias','AUTH','INDEPENDENT_RELEASE')):continue
            log(k,i,row)
    t=json.loads(items['C8928'])
    log('OBSERVATION template',t['alias'],t['runtime']['python'],t['runtime']['versions'])
    eq('prior exe in lock',t['runtime']['python']['sha256'] in items['C4416'],True)
    eq('prior alias in lock',t['alias'] in items['C4416'],True)
    eq('prior missing versions',[(k,v) for k,v in sorted(t['runtime']['versions'].items()) if v is None],[('h5py',None),('python',None)])
    eq('pins',len(sources),17)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
