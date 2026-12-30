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
    ds={"C8446":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"C8447":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"C8448":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],"C8449":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],"C8277":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md","9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"],"C8278":["cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt","8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff"],"C8438":["cl1329_keyan11/direct_30e/records/a04_held_e.tsv","b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"],"C5512":["cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md","ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577"],"C5513":["cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt","a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078"],"C5514":["cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md","737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9"],"C5515":["cl1332_mtr_nuplan_118/aux_28i/CLAIMS_HANDOFF_NM_28I.txt","ff3f8be598529b3c78aca1df4f6e9ccd1f3efa13ed45cc29e2da9fd8afe1630e"],"C5516":["cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md","d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf"],"C5517":["cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt","50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d"]}
    for k in (8277,5512,5514,5516,8446,8448):
        p,h=ds['C'+str(k)]
        s=pair(T/p,h,ds['C'+str(k+1)][1])
        for n,l in enumerate(s.splitlines(),1):
            if k in (5514,5516) and not re.search(r'04|范围|历史|可换|全窗|range_',l,re.I):continue
            if k in (8446,8448) and (l.startswith('C') or not re.search(r'范围|历史|计数|nuPlan|可换|全窗|原折|原序|掩码',l)):continue
            log('BASIS',k,n,l)
    p,h=ds['C8438']
    for n,l in enumerate(pin(T/p,h).decode('utf-8-sig').splitlines(),1):
        if n==1 or re.search(r'\bNM\b|MTR.*nuPlan|nuPlan.*MTR',l,re.I):log('ROW',n,l)
    log('SCOPE original administrative scope and call references for MTR nuPlan dev only. No revalidation of methods or data.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
