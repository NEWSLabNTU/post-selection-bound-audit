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
    ds={"C5518":["cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md","657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"],"C5519":["cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt","f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"],"C5520":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py","fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"],"C5521":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/calls_q7.tsv","ceb4505a4b541b38c4aae57e28acb47e45518209d9ebefedc9ad18feb2125b43"],"C5522":["cl1329_keyan11/range_a04_28h/route_h.py","88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"],"C5523":["cl1329_keyan11/range_a04_28d_distance/history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],"C5524":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py","7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3"],"C5525":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py","120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"],"C5526":["cl1329_keyan11/range_a04_28e/counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],"C5527":["cl1329_keyan11/range_a04_28d_distance/summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"]}
    for k in [5518,5520,5521,5522,5523,5524,5525,5526,5527]:
        f,h=ds['C'+str(k)]
        s=pair(T/f,h,ds['C5519'][1]) if k==5518 else pin(T/f,h).decode('utf-8-sig')
        for n,l in enumerate(s.splitlines(),1):
            if k==5521 and n>1 and not re.search(r'NM|nuPlan.*MTR|MTR.*nuPlan|adapt_nm',l,re.I):continue
            if k in (5525,5526,5527) and not re.search(r'^def |^class |base|increment|contract|accept|import|^@',l):continue
            log('SRC',k,n,l)
    log('SCOPE named common interface software, own NM cell adaptation handoff only. No original objects or scoring.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
