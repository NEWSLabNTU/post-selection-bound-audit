"""P12 DenseTNT B, distinct same-batch View proposal. No standalone entry or authority.
The original keeper must authenticate the exact derivation before any role is opened.
The prior direct-View interface is unchanged. Never attempt a second route on failure.
"""
from hashlib import sha256
from pathlib import Path
import os
import sys
import time

METER='9be5f08bf73aa1a668ae408947c64c5172b3d2d6131c749d187bf73005693655'
# Public origin evidence only. These do not confer permission to read.
PROOF={'native':'4fe2e08583a37ab0cfd5f39bd03ac1e0793ab36c2a958555595903c3df07651d',
       'cache':'e6561b3246eb176fdf1f75152a9818a7a4e41aee3dda3c705c54158694cba7a5',
       'features':'4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266'}
TRACE='185b2606d8b8a170a5731f3463d69a58c84a0700e3a94e263124ad4dc61026c4'
SCHEMA={
 'native':'window_id scenario_id sdc_id anchor roster outside payload payload_sha256 source_shard tracks map_features signal_steps pose actions',
 'cache':'window_id scenario_id superset_index status meta_file npz_file meta_sha256 npz_sha256 native deletion replacement order',
 'features':'id fold speed context history eligible_context N L',
 'history':'slot_ids cand_ids s0_obj_trajs s0_obj_trajs_mask cand_obj_trajs cand_obj_trajs_mask'}
COLUMNS=(tuple(('context_'+str(i),'T1-context') for i in range(18))+
         (('N/100','count'),('L/100','count'),('speed','original'))+
         tuple(('top_'+str(i)+'_'+c,'m') for i in (9,19,29) for c in 'xy')+
         (('std_29_x','m'),('std_29_y','m')))

def need(ok,field):
    if not ok:
        raise ValueError(field)

def recipe(r,a):
    """Computed independently before reading. The keeper binds this value externally."""
    return r.a.ident(['P12/same-batch/29N/1','DenseTNT','F0-29',COLUMNS,a.TAG,a.CLOSE_IDENT,
                      a.REFERENCE,a.SHARED,SCHEMA,PROOF,TRACE,'superset_index','sdc/raw20/pose',
                      'womd-fold-v1|',5])

def source_check(r,a,scope):
    need(scope['view']==recipe(r,a),'view-method')
    for name,digest in PROOF.items():
        need(scope['members'][name]['proof']==digest,'shared-proof')
    for name,fields in SCHEMA.items():
        need(sorted(scope['schemas'][name])==sorted(fields.split()),'full-schema')
    need((r.core.m.MODEL,r.core.m.VIEW,r.core.m.COLUMNS)==('DenseTNT','F0-29',COLUMNS),'registered-view')

def derive(r,a,closed,native,cache,*,retain=None):
    """Original-holder side of the comparison. Never consumes a projection or its view."""
    ident=r.a.ident
    n={}
    for row in r.core.lines(native):
        need(type(row) is dict and set(row)==set(SCHEMA['native'].split()),'native-schema')
        w=row['window_id']
        need(type(w) is str and w and w not in n and w==row['scenario_id']
             and type(row['sdc_id']) is int and row['anchor']==20 and type(row['anchor']) is int
             and r.core.m.series(row['pose'],3),'native-axis')
        n[w]=ident([w,row['sdc_id'],20,row['pose']])
    mapping={}
    for row in r.core.lines(cache):
        need(type(row) is dict and set(row)==set(SCHEMA['cache'].split()),'cache-schema')
        w=row['window_id']
        idx=row['superset_index']
        need(type(idx) is int and 0<=idx<a.SUPERSET and w==row['scenario_id'] and
             row['status']=='cached' and w in n and w not in mapping,'cache-axis')
        mapping[w]=idx
    need(len(set(mapping.values()))==len(mapping)==len(n)==len(set(n.values()))==a.NWIN,'view-cover')
    axis=tuple(sorted(mapping,key=mapping.__getitem__))
    lexical={key:i for i,key in enumerate(sorted(n,key=lambda w:w.encode('utf-8')))}
    order=ident([[w,mapping[w],lexical[w]] for w in axis])
    folds=ident([[w,int.from_bytes(sha256(('womd-fold-v1|'+w).encode('utf8')).digest(),'big')%5] for w in axis])
    for seed in a.SEEDS:
        row=closed['ledgers'][seed]
        need(ident(dict(seed=int(seed),intake=closed['intakes'][seed],S0_F0_sha=row['S0_F0_sha'],
                        order=order,folds=folds,reference=a.REFERENCE))==row['readback_sha'],'independent-B4')
    if retain is not None:
        retain.hold_axis(order,folds,native,cache)
    return r.core.m.world.link.View('DenseTNT','F0-29',COLUMNS,axis,tuple(n[w] for w in axis))

def drive(r,keeper,a,closed,document,pin,identity,fetch,*,retain_modes=False):
    need(type(document) is bytes and r.a.pin(pin) and r.a.sha(document)==pin,'scope-bytes')
    release=r.a.strict(document)
    expected,_=r.core.scope(closed,a,release)
    source_check(r,a,release)
    need(keeper.confirm(pin,tuple((k,v,release['members'][k]['proof']) for k,v in expected.items())) is True,
         'independent-proof')
    stamps={k:identity(k) for k in expected}
    need(len({s[:2] for s in stamps.values()})==len(expected),'aliased-file')
    sizes={k:s[5] for k,s in stamps.items()}
    q=keeper.room(pin,tuple(sizes.items()))
    need(r.budget_joint.usable(q,a,sizes,time.time_ns(),pin) is True,'budget')
    need(keeper.locked(q['generation'],pin) is True,'allocation')
    seen=[]
    def take(role,spans):
        need(role==tuple(expected)[len(seen)] and keeper.current(pin) is True,'current')
        out=fetch(role,spans,stamps[role])
        seen.append((role,stamps[role]))
        return out
    held={}
    for key in ('native','cache'):
        chunk=take(key,())
        need(type(chunk) is tuple and len(chunk)==1 and type(chunk[0]) is bytes and
             len(chunk[0])==sizes[key] and r.a.sha(chunk[0])==expected[key],'axis-bytes')
        held[key]=chunk
    view=derive(r,a,closed,held['native'][0],held['cache'][0],retain=keeper if retain_modes else None)
    del chunk
    def use(role,spans):
        if role in held:
            need(not spans and keeper.current(pin) is True,'prefix-binding')
            return held.pop(role)
        return take(role,spans)
    result=r.core.assemble(closed,a,release,use,view,retain_modes=retain_modes)
    need(not held and tuple(k for k,t in seen)==tuple(expected) and keeper.current(pin) is True,'read-set')
    need(result[1] is view and result[0].view is not view and result[0].view==view,'expected-view')
    need(keeper.reconcile(pin,tuple(seen)) is True,'open-audit')
    return result

def bind(r,keeper,*,retain_modes=False):
    def once():
        r._site()
        close,document,pin=keeper.admit(r.a.TAG,r.a.CLOSE_IDENT,tuple(r.a.FIXED))
        try:
            need(type(close) is bytes,'original-close')
            return drive(r,keeper,r.contract(),r.a.close_record(close),document,pin,r.a.metadata,r._fetch,retain_modes=retain_modes)
        except BaseException:
            keeper.failed()
            raise
    return r._once(once)

def retain_same_batch(link,ctx,teacher,projected,*,bank,ids,prior,eng,write_and_readback):
    """Inside the authorized owner and the supplied W6 attachment.
    projected is the one bind(...,retain_modes=True)() result. The holder
    authenticates bank, prior, ids, engine and writer for this exact batch.
    No access path, simulation fallback or second reader is available here.
    """
    proj,view=projected
    job=ctx.job
    np=job.np
    need(ctx.name=='DenseTNT' and proj.acts is not None and
         callable(write_and_readback) and eng is not None,'retention-owner')
    need(teacher is ctx.teacher and proj.view==view and proj.cell.keys==view.axis,
         'retention-alignment')
    need(type(bank) is tuple and len(bank)==len(view.axis),'target-count')
    for (key,pin,y),w,anchor in zip(bank,view.axis,view.pins,strict=True):
        need((key,pin)==(w,anchor) and type(y) is np.ndarray and y.dtype==np.float64
             and y.shape==(30,2) and not y.flags.writeable and np.isfinite(y).all(),
             'target-buffer')
    # Keep the three original tolerances separate. Do not infer unavailable gates.
    tags=tuple(job.pkt.TAGS)
    need(tags==('06','07','08') and set(prior)==set(proj.acts)==set(tags),'first-scope')
    for tag in tags:
        seed=prior[tag]
        need(seed['model']==ctx.name and seed['seed']==int('202610'+tag)
             and tuple(seed['axis'])==proj.cell.keys and all(
                 key in seed['gain_mm'] for key in job.pkt.OLD),'first-origin')
    origin=job.NS(bank=bank,acts=proj.acts)
    return link.mechanism(ctx,proj,view,ids,prior,origin,eng,
                          write_readback=write_and_readback)


def retained_worker(keeper,mt,*,channels,worker_pids,acquire,
                    write_protected,read_protected):
    """Called in the admitted DenseTNT worker with the owner's live inputs.
    The caller owns the six processes, protected sink and exit handling.
    No simulator, target provider, automatic launch or fallback lives here.
    """
    need(callable(write_protected) and callable(read_protected) and
         callable(acquire),'retained-inputs')
    base=Path(__file__).resolve().parent.parent/'joint_n'/'fit_r3'/'meter_r3.py'
    need(Path(mt.__file__).resolve()==base and sha256(base.read_bytes()).hexdigest()==METER,'meter-version')
    link=mt.engine()
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and all(os.environ.get(k)=='1'
         for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')),'cpu-only')
    ctx,r,teacher=mt.load_worker(link)
    r._site()
    from multiprocessing.connection import Connection
    profile=ctx.job.link.paired_h
    need(type(channels) is tuple and len(channels)==profile.TEAM_SIZE==6 and
         all(type(ch) is Connection and not ch.closed and ch.readable and ch.writable
             for ch in channels) and len({ch.fileno() for ch in channels})==6,'channels')
    need(type(worker_pids) is tuple and len(worker_pids)==6 and
         all(type(i) is int and i>0 and i not in (os.getpid(),os.getppid()) for i in worker_pids)
         and len(set(worker_pids))==6,'team')
    need(tuple(ctx.job.pkt.OLD)==('S','CG','N6','C'),'first-arms')

    def write_and_readback(payload):
        receipt=write_protected(payload)
        need(receipt is not None,'protected-receipt')
        stored=read_protected(receipt)
        need(stored is not payload and len(stored)==len(payload)==3 and all(
            a is not b for a,b in zip(payload,stored,strict=True)),'independent-return')
        return stored

    measured_next=ctx.job.measured_next
    with profile.attached(channels), measured_next.Engine31H2() as eng:
        profile.require_team()
        peers=profile._parts._current.get()
        need(tuple(peers)==channels and tuple(peers.values())==worker_pids,'peer-order')
        need(keeper.attach_observer() is True,'access-control')
        projected=bind(r,keeper,retain_modes=True)()
        bank,ids,prior=acquire(keeper,projected,profile)
        profile.schedule_ok(ids,len(bank))
        return retain_same_batch(link,ctx,teacher,projected,bank=bank,ids=ids,
                                 prior=prior,eng=eng,write_and_readback=write_and_readback)
