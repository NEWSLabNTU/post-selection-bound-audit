"""PC isolation: no server code invocation, no import of an originating model or tool."""
import hashlib,json,sys,traceback,re
from contextlib import redirect_stderr,redirect_stdout
from pathlib import Path
from types import ModuleType
W=Path(__file__).resolve().parent
T=W.parents[1]
h=lambda data:hashlib.sha256(data).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if type(x)!=type(y) or x!=y: raise AssertionError(k)
def verdict(tag,fn,expect=True):
    try:
        x=fn()
        ok=x is not False
    except ValueError as e:
        print('refusal',tag,str(e))
        ok=False
    eq(tag,ok,expect)
def tests():
    b=(W/'gate08.py').read_bytes()
    eq('source',h(b),'100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0')
    g=ModuleType('gate08')
    exec(compile(b,'gate08.py','exec'),g.__dict__)
    from pathlib import PurePosixPath
    g.E=PurePosixPath(g.E.as_posix())
    g.D=PurePosixPath(g.D.as_posix())
    eq('stages',g.DEVICES,{'I01':0,'P01':0,'T01':4608,'B01':9216})
    for name in g.DEVICES:
        raw=(W/'requests'/('DEV08_'+name+'.sh')).read_text(encoding='utf8')
        eq(name+' invocation',raw.splitlines()[3],"exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - "+name+" <<'CL829_END_DEV08'")
        eq(name+' exact code',raw.splitlines()[4:-1]==b.decode().splitlines(),True)
    sums={s[66:]:s[:64] for s in (T/'cl1332_mtr_nuplan_118/exec/score_gates/SUMS_r2.txt').read_text().splitlines()}
    for rel,sha in g.PINS.items():
        if rel in sums:eq(rel,sha,sums[rel])
    for path,want in [('cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_formal_s08.json',g.PROD['formal']),('cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_certificate_s08.json',g.PROD['certificate']),('cl1332_mtr_nuplan_118/exec/s08_seed/jobs/gpu1_cert_off_s08.json',g.JOB_SHA),
                      ('cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py',g.CODE),('cl1332_mtr_nuplan_118/exec/score_gates/t124_mtr.py',g.PINS['t124_r1/t124_mtr.py']),('cl1332_mtr_nuplan_118/exec/score_gates/t3_mtr.py',g.PINS['t3_r1/t3_mtr.py']),
                      ('cl1332_mtr_nuplan_118/exec/score_gates/ties_mtr.py',g.PINS['ties_r1/ties_mtr.py']),('cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py',g.PINS['packing_r1/packing_parallel.py'])]:
        eq(path,h((T/path).read_bytes()),want)
    job=json.loads((T/'cl1332_mtr_nuplan_118/exec/s08_seed/jobs/gpu1_cert_off_s08.json').read_bytes())
    verdict('job',lambda:g.gpu_job(job))
    verdict('job foreign seed',lambda:g.gpu_job(dict(job,seed=20261007)),False)
    verdict('job foreign checkpoint',lambda:g.gpu_job(dict(job,checkpoint_sha256='a'*64)),False)
    for role,batch in [('formal',128),('certificate',1)]:
        head=dict(model=dict(seed=20261008,checkpoint_sha256=g.CK,run_id=g.RUN,checkpoint_epoch=40),
            code={g.PROGRAM.name:g.CODE},flags=dict(matmul_precision='highest'),order='natural',window_order=[None]*2915,
            kind='ledger',scientific_ledger=True,packing=role,batch_size=batch,job_sha256=g.PROD[role],ledger_jsonl_sha256=g.TABLE[role],cache_header_sha256=g.WL)
        verdict(role,lambda:g.check_head(head,role))
        verdict(role+' wrong ledger',lambda:g.check_head(dict(head,ledger_jsonl_sha256='7'*64),role),False)
    old=dict(gate='T1_T2_T4',windows=100,actions=146358,deletions=3100,replacements=143158,T1_windows_equal=100,
             T2_not_restored=0,T4_actions_wrong=0,T4_windows_ids_ok=100,input_receipts_equal=100,program_sha256=g.PINS['t124_r1/t124_mtr.py'],
             windows_sha256=g.WL,status='pass',labels_read=False)
    verdict('common T124',lambda:g.inputs(old))
    verdict('foreign inputs',lambda:g.inputs(dict(old,windows_sha256='1'*64)),False)
    ids=dict(formal='a'*64,certificate='b'*64)
    par=dict(stage='I01',seed=20261008,checkpoint_sha256=g.CK,ledgers=g.TABLE,headers=g.HEAD,windows=g.WL,list_sha=g.INPUTS,
             cache=g.CACHE,actions=2563170,n_windows=2915,rc=0,indices=ids)
    verdict('I01',lambda:g.check_parent(par))
    verdict('foreign I01',lambda:g.check_parent(dict(par,seed=20261006)),False)
    verdict('different support',lambda:g.check_parent(dict(par,list_sha='d'*64)),False)
    high=dict(schema='cl787-packing-v1',formal_sha256=ids['formal'],certificate_sha256=ids['certificate'],actions=2563170,status='hold',max_xy_mm=1.01)
    verdict('preserve hold',lambda:g.packing(high,ids))
    verdict('foreign index',lambda:g.packing(dict(high,formal_sha256='c'*64),ids),False)
    verdict('wrongly clear hold',lambda:g.packing(dict(high,status='ready'),ids),False)
    rank=dict(gate='RANK',seed=20261008,checkpoint_sha256=g.CK,windows=2915,windows_total=2915,actions=2563170,
             digest_differences=0,order_violations=0,status='pass',ledger_jsonl_sha256=g.TABLE['formal'],windows_sha256=g.WL,
             packing='formal',program_sha256=g.GATE,labels_read=False,controls=3,controls_refused=3)
    verdict('rank',lambda:g.gate_rank(rank))
    verdict('foreign rank',lambda:g.gate_rank(dict(rank,seed=20261007)),False)
    table={a+' R0prime':dict(inputs=n,compared=n,changed=0) for a,n in [('A',959),('B',3100)]}
    pad=dict(gate='T3',seed=20261008,checkpoint_sha256=g.CK,worker_rc=[0,0],repeat_bitwise=True,support_as_registered=True,
        positive_control_changes=True,job_sha256=g.JOB_SHA,list_sha256=g.INPUTS,under_sha256=g.PINS['t3_r1/UNDER.json'],
        program_sha256=g.PINS['t3_r1/t3_mtr.py'],labels_read=False,status='sensitive_to_padding',table=table)
    verdict('T3 sensitivity retained',lambda:g.t3(pad))
    verdict('changed repeat',lambda:g.t3(dict(pad,repeat_bitwise=False)),False)
    verdict('foreign T3',lambda:g.t3(dict(pad,seed=20261006)),False)
    order=dict(gate='B10',orders_sha256=g.ORDERS,job_sha256=g.JOB_SHA,program_sha256=g.GATE,seed=20261008,checkpoint_sha256=g.CK,
        certificate_ledger_jsonl_sha256=g.TABLE['certificate'],labels_read=False,status='pass',
        facts=dict(windows=100,actions=3200,orders=12800,orders_wanted=12800,worker_rc=[0]*8,base_differs_from_certificate=0))
    verdict('B10',lambda:g.b10(order))
    verdict('foreign B10',lambda:g.b10(dict(order,seed=20261007)),False)
    verdict('B10 no positive receipt',lambda:g.b10(dict(order,status='over_line')),False)
    for need in (4608,9216):
        read='1, GPU-911e7491-9515-5b40-860a-2a3e24c60be8, NVIDIA GeForce RTX 4090, '
        verdict('enough '+str(need),lambda:g.capacity(read+str(need),need))
        verdict('short '+str(need),lambda:g.capacity(read+str(need-1),need),False)
    print('PASS PC fixtures only. No SSH, GPU, site materials or job execution.')
if __name__=='__main__':
    with (W/'records/test08.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:tests()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
