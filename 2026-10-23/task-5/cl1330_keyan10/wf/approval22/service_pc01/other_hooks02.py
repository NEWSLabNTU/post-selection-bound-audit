"""Run immediately following check_hooks in the same synthetic-only harness."""
from check_hooks import A,T,D,H,sha,pin,read,source,c,check,deny,NS,ast,defaultdict,contextmanager,time,json
d=source('source13',D/'source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
import types
fixture_path=D/'fixture13_r2.py'
synthetic=types.ModuleType('fixture13')
synthetic.__file__=str(fixture_path)
fixture_bytes=read(fixture_path,'57503f32f10e39892a485f2c10b062c5ae41e5708f5d6136dc9666122e1c00ca')
exec(compile(fixture_bytes,str(fixture_path),'exec'),vars(synthetic))
roster=source('roster22',A/'roster22.py','8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8')
js=read(T/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py',
        'fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')
blocks=synthetic.extract(js,{'connected_blocks'},dict(defaultdict=defaultdict)).connected_blocks
rows,dates=synthetic.build()
r=dict(list_sha256=d.LIST,verified_mapping_sha256=d.MAP,recordings=roster._map(rows))
ref=read(D/'SYNTHETIC_DAYS.json','87bd24c008bf4b721c254bebec69c6b96fb60942fb2f8ab1e144bba6b77b7a37')
expected=json.loads(ref)
tr=('vehicle_day,city\n'+''.join(dates[20+i%44]+'_veh-'+str(500+i)+',other-city\n' for i in range(564))).encode()
# Test module only. No files or external pins modified.
d.TRAIN=sha(tr)
flags=[dict(day=[v['city'],k],date_seen_dev=v['date_seen_dev']) for k,v in expected.items()]
ex=d.encode(dict(schema='cl999e-ho7b-exposure-v1',exclusion_list='m0',daily_flags=flags,inputs=dict(
    list_sha256=d.LIST,dev_registry_sha256=d.DEV,training_pool_registry_sha256=d.TRAIN,assembler_sha256=d.ASSEMBLER)))
ex=ex.ljust(69812)
d.EXPOSURE=sha(ex)
def dates_case(fault=''):
    def grant(h):
        return NS(host=h,sender=243,receiver=241,truth_join=False,source_sha256=d.TRAIN,
            item13_sha256=pin('item'),source_path=c.TRAIN_PATH,roster_sha256=sha(d.encode(r)))
    queue=[]
    def send(g,data,h):
        queue.append((data,h))
        return True
    a=NS(verified_grant_for_this_process=lambda:grant(243),take_registry_once=lambda g:tr,send_verified_dates=send)
    src=c.DateSide(a,d)
    projected=src.export243()
    if fault=='reuse':src.export243()
    data,h=queue.pop()
    if not (projected==h==sha(data) and set(json.loads(data))=={'source_sha256','recordings','dates'}
            and b'veh-' not in data and b'other-city' not in data):raise AssertionError('projection shape')
    proof=NS(item13_sha256=pin('wrong' if fault=='scope' else 'item'),source_sha256=d.TRAIN,
             projection_sha256=pin('wrong') if fault=='proof' else h)
    b=NS(verified_grant_for_this_process=lambda:grant(142 if fault=='host' else 241),
         authenticated_projection=lambda g:proof,receive_verified_dates_once=lambda g,p:data,
         commit_private=lambda g,p,n,s:n==expected and s['sizes']==[150,92,1] and fault!='commit')
    result=c.DateSide(b,d).seal241(r,ex if fault!='exp' else ex[:-1],blocks)
    check('A13 private map 243 day digest',result,sha(d.encode(expected)))
dates_case()
for fault in ['reuse','scope','proof','host','commit','exp']:
    deny('A13 '+fault,lambda:dates_case(fault))

relay=source('relay30',H/'relay30.py','93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e')
def test(stage,prior,fault=''):
    s=relay.spec(stage,pair=pin(stage),item13_sha256=pin('item'),inventory_sha256=pin('inv'),
        link=pin(stage+'link'),limit_bytes=1024,files=4,expires_ns=time.time_ns()+60000000000)
    def pub(h):
        return dict(host=h,spec_sha256=sha(relay.wire(s)),keys=pin((stage,h,0))+pin((stage,h,1)))
    u,v=pub(241),pub(142)
    key=relay.pair_sha(s,u,v)
    pc=dict(session=key,eof=fault!='eof',exit_codes=[0,0],wire_bytes=[101,211],
            wire_sha256=[pin('forward'),pin('reverse')],frames=[7,7])
    src=dict(session=key,stage=stage,link=s['link'],files=4,bytes=240,ack_sha256=pin('ack'),
            **{k:pc[k] for k in ('wire_bytes','wire_sha256','frames')})
    dst=dict(src)
    if fault=='closure':dst['bytes']+=1
    receipt={s['sender']:src,s['receiver']:dst}
    done=pin(stage+'done')
    pins=None if stage=='project' else dict(permit=pin('fwd'),access=pin('access'),done=done)
    live=NS(spec=s,item13_sha256=s['item13_sha256'],inventory_sha256=s['inventory_sha256'],
            truth_join=False,reconciled=[] if fault=='missing' else prior,
            pair_sha256=key,public241=u,public142=v,permit_pins={'241':pin('a'),'142':pin('a' if fault=='permit' else 'b')},
            prior_pins=pins,forward_done_sha256=pin('other') if fault=='done' else done,
            forward_exit=0,no_stop=fault!='stop',approved_binary_handles=lambda:(None,None),
            authenticated_closure=receipt.__getitem__,commit_and_readback=lambda *a:fault!='commit')
    @contextmanager
    def slot(x):
        if x!=stage:raise AssertionError(x)
        yield live
    # Only replace binary process IO, never start SSH.
    stub=NS(STAGES=relay.STAGES,validate=relay.validate,pair_sha=relay.pair_sha,reconcile=relay.reconcile,
            once=lambda *args:pc)
    out=c.relay_stage(NS(consume_once=slot),stub,stage)
    check(stage+' reconcile',out,key)
    return dict(stage=stage,session=key,item13_sha256=s['item13_sha256'],inventory_sha256=s['inventory_sha256'])
past=[]
for stage in relay.STAGES:past.append(test(stage,past))
for f in ['eof','closure','missing','permit','done','stop','commit']:
    deny('relay '+f,lambda:test(relay.STAGES[1],past[:1],f))
print('PC fixtures only. No live credentials, private bytes, launch, grant, locks, endpoints, or real exit checks.')
