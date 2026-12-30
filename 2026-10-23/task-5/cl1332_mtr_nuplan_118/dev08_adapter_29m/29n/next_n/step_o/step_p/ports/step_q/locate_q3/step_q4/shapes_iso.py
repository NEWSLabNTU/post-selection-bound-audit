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
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C8821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
      "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
     ],
     "C3201": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
      "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
     ],
     "C8462": [
      "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
      "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
     ],
     "C4063": [
      "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
      "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
     ],
     "C8916": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/accept_link06.py",
      "c6ff99492f97600feaf959b4c3883d090c9e40ccdb4288eb7cad4b8b6abfe44f"
     ],
     "C7708": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PACK_READY_4.md",
      "1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408"
     ]
    }
    v={k:pin(T/n,h) for k,(n,h) in p.items()}
    for k in ['C7696','C8928','C8821','C4063']:
        obj=json.loads(v[k])
        log(k,'keys',sorted(obj))
        if k=='C8928':
            log('envelope',{j:o for j,o in obj.items() if j not in ['runtime','imports','deployment']})
            log('core',obj['runtime']['python'],obj['runtime']['versions'])
        if k=='C7696':
            log('new layout',{j:o for j,o in obj.items() if j not in ['core','companion','files','members']})
            log('core',obj.get('core'))
        if k=='C8821':
            log('template',repr(v[k].decode('utf-8-sig'))[:1900])
    for k in ('C3201','C8462','C8916'):
        for i,r in enumerate(v[k].decode('utf-8-sig').splitlines(),1):
            if (k=='C3201' and (i<30 or 'module' in r.lower())) or (k=='C8462' and (i<30 or 145<=i<=151)) or (k=='C8916' and 'keeper' in r):
                log(k,i,r[:220])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
