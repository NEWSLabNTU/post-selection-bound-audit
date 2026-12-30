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
    ds={"C9497":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30L.md","053e48943d7cb9ce5b4961aa29d1cc8c7d70971ce69d470ca9ecd243b8429dd1"],"C9498":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30L.txt","3468005485dc8d7404f9ad586e0e6b34034a8843fa8e2352197b0d852100b227"],"C9499":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30L.txt","27a2cba3e07f09b8b48342b806f0fcb34030fd6df9c0ba89b8986e36534d598f"],"C9570":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30L_r2.md","e63baa962c49486316f5f15d7ba0fce9e0ca3c4d6f003e091bca9b12cae96afa"],"C9571":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30L_r2.txt","fd23af609bd78987767e4140c90d81ecbd92d1e9a00b89c261d365eb1e09b883"],"C9572":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30L_r2.txt","d8118eb197803f6da9b9ce65a1c537c4c4e4be0093149c17637a84bbb44445ed"],"C9415":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30l.txt","aa29d09407ceee883cc9b7a99c48255fbbe2b52a811eae09dc2bfb89ad523be2"],"C7107":["cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py","339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"],"C9418":["cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/stdout.txt","61fec3e11a21c8dde9d1ee30d6c0d13dba2babad25942624f366a68eb8ebdb06"]}
    src={k:pin(T/path,h) for k,(path,h) in ds.items()}
    old=src['C9497'].decode('utf-8-sig').splitlines()
    new=pair(T/ds['C9570'][0],ds['C9570'][1],ds['C9571'][1]).splitlines()
    reason=src['C9498'].decode('utf-8-sig').splitlines()[-3:]
    log('original reason kept',reason)
    eq('original refusal only',reason[0]=='flags: 1' and reason[1].startswith('line 11: digest ') and reason[-1]=='RESULT: REFUSE',True)
    eq('time fill',old[3][old[3].index('。'):],new[3][new[3].index('。'):])
    old[3]=new[3]
    eq('only approved citation changed',[j for j,(a,b) in enumerate(zip(old,new),1) if a!=b],[11])
    eq('same lines',len(new),len(old))
    before,after=old[10],new[10]
    rx=src['C7107'].decode('utf-8-sig').splitlines()[44]
    val=src['C9415'].decode('utf-8-sig').splitlines()[41]
    log('SOURCE receive.py 45',rx)
    log('EVIDENCE receive_30l.txt 42',val)
    inner=re.search('字段原值为 ([0-9a-f]{64})，见',before).group(1)
    eq('same inner value',inner in val,True)
    eq('same outer value',ds['C9418'][1] in before and ds['C9418'][1] in after,True)
    eq('reference only',before.replace('字段原值为 '+inner+'，见 records/receive_30l.txt 第 42 行','字段取原 receive.py 第 45 行，本次内层原值见 records/receive_30l.txt 第 42 行')==after,True)
    diff='\n'.join(difflib.unified_diff(old,new,'first after fill, normalized time','r2 after fill',n=0,lineterm=''))+'\n'
    put(Z/'citations_p12_l.diff',diff.encode('utf-8'))
    log('SUMMARY authorized documentary change only. Neither receiver nor measurement repeated.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
