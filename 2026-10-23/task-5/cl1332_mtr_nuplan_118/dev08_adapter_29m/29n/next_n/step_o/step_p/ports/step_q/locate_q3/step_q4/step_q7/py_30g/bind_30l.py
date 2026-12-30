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
    from types import ModuleType
    ds={"C8903":["cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md","8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"],"C8904":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt","3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"],"C9043":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"C9044":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt","1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C6731":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6882":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh.in","c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29"],"C6881":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/resume_e1_j.txt","129cf0d4fcd893c64f5981f2f373e8007c80a1785040656ec8998b4f74fc4a33"],"C6734":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md","29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75"],"C6735":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt","af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5"],"C6110":["cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py","c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C6100":["cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md","ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"],"C6101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt","5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C9100":["cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md","3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"],"C9101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt","3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"]}
    for k,c in [('C8903','C8904'),('C9043','C9044'),('C6734','C6735'),('C6100','C6101'),('C9100','C9101')]:
        pair(T/ds[k][0],ds[k][1],ds[c][1])
    src={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('SCOPE 30L local binding only. Path string input, no lookup on station or in the local filesystem for that name. No log open, no submission.')
    hand=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    supplied='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md'
    signed='c20ee9a14f96221b27ca12a7f757c89f196bd40ec4ee984d8fd701def8827b3a'
    for i,raw in enumerate(hand.open('rb'),1):
        if i!=38373:continue
        row=json.loads(raw)
        body=str(row.get('payload',{}).get('output',''))
        log('HANDOVER',i,row['timestamp'],sha(raw))
        eq('approved binding',all(k in body for k in (supplied,signed,'原 pack_join_j.bind','不准发站','交接首稿只改引注','不用重做验收')),True)
        break
    else:raise ValueError('handover')
    eq('path string UTF8 only',sha(supplied.encode('utf-8')),signed)
    mod=ModuleType('pack_join_j')
    exec(compile(src['C6731'],'pack_join_j.py','exec',dont_inherit=True),vars(mod))
    draft=src['C6882']
    eq('original slot count',draft.count(mod.MARK),1)
    result=mod.bind(draft,ds['C6882'][1],supplied,signed)
    a,b=draft.split(mod.MARK)
    eq('exact prefix and suffix, one change',result==a+supplied.encode()+b,True)
    eq('LF and all bindings complete',(result.count(mod.MARK),result.count(b'\r'),result.count(supplied.encode())),(0,0,1))
    dest=W/'P06_JOIN_30J.sh'
    eq('fixed name',T/mod.DEST,dest)
    if dest.exists():
        eq('existing bytes reused',sha(dest.read_bytes()),sha(result))
    else:put(dest,result)
    log('BOUND',mod.DEST,len(result),'bytes',len(result.splitlines()),'lines',sha(result))
    log('COMMAND',mod.COMMAND)
    log('CHANGE offset',len(a),'slot bytes',len(mod.MARK),'replacement bytes',len(supplied.encode()),'suffix length',len(b))
    for k in ('C6731','C6732','C6730','C6110','C6111','C6113','C6123','C6129','C6100','C5046'):
        for n,line in enumerate(src[k].decode('utf-8-sig').splitlines(),1):
            if (k=='C6100' and n<=10) or (k=='C6731' and n in (66,67,68,111,112,113,117,119,120)) or (k=='C6730' and 15<=n<=22) or (k!='C6100' and re.search(r'def |fresh|age_ns|now_ns|at_ns|deadline|ttl|valid_|issued_|issue_ns|until|lease|window|duration|[0-9]_000_000|timeout|observed_ns|anchor|stale|earliest|since_ns',line,re.I)):
                log('SRC',k,n,line[:1050])
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
    eq('final readback',sha(dest.read_bytes()),sha(result))
    log('SUMMARY one template slot bound offline, output held for review, no live P06 command')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
