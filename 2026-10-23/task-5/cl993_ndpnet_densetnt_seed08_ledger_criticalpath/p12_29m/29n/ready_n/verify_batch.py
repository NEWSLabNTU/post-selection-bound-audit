"""Only the new independent View derivation. Entirely invented buffers. No run of any fitting."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import os,sys,json
D=Path(__file__).resolve().parent
F=D.parent/'joint_n'/'fit_r3'
def eq(k,v,w):
    print(k,'observed=',v,'expected=',w,flush=True)
    if v!=w:
        raise AssertionError(k)
for n in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[n]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
req=json.loads((D/'REQUEST_DENSE_BATCH_29N.json').read_bytes())
for file,h in req['software'].items():
    eq(file,sha256((D/file).read_bytes()).hexdigest()==h,True)
eq('hand',sha256((F/'hand_r3.py').read_bytes()).hexdigest(),'6d0f676b1dc5252ea6c3f9b70f6ccb6a8f39e5f9facad225d259a6c90d8c1391')
eq('unissued',(req['issued'],req['approval'],req['resource_contract']['actual_budget']),(False,None,None))
eq('separate runtime',(sys.flags.isolated,sys.dont_write_bytecode,__debug__),(1,True,True))
sys.path[:0]=[str(D),str(F)]
import batch_n as b, meter_r3 as mt
link=mt.engine()
ctx,r,_=mt.load_worker(link)
import hand_r3 as hand
eq('teacher not run',ctx.name,'DenseTNT')
eq('origin refs',all(req['origin_proof'][k]==v for k,v in b.PROOF.items()) and
    req['origin_proof']['receipt']==b.TRACE,True)
m=ctx.reader
a0,c0,items0,v0,rel0=hand.synthetic(m)
eq('toy identity only',a0.TAG,'invented-only')
keys={x:v.split() for x,v in b.SCHEMA.items()}
def expand(key,fill):
    out=[]
    for obj in r.core.lines(items0[key][0]):
        fill(obj)
        out.append(hand.line(obj))
    v=b''.join(out)
    items0[key]=(v,)
    a0.SHARED[key]=hand.sha(v)
    rel0['members'][key]['content']=hand.sha(v)
    rel0['members'][key]['proof']=b.PROOF[key]
def native(row):
    row.update(payload='unused',payload_sha256=hand.sha(b'fiction'),source_shard='no file',
               tracks=len(row['roster']+row['outside']),map_features=0,signal_steps=21)
def cache(row):
    row.update(meta_file='none',npz_file='none',meta_sha256=hand.sha(b'f'),npz_sha256=hand.sha(b'g'),
               native=1,deletion=0,replacement=0,order=0)
def feature(row):
    # Only shapes consumed in this new step are under test. Other columns are inert.
    h=row['history']
    h.pop('extra_past')
    h.update(s0_obj_trajs=[],s0_obj_trajs_mask=[],cand_obj_trajs=[],cand_obj_trajs_mask=[])
expand('native',native)
expand('cache',cache)
expand('features',feature)
rel0['schemas']=keys
a0.INDEX=a0.SHARED['native']
# Update only the synthetic header fields that explicitly refer to the expanded native table.
for seed in a0.SEEDS:
    k=seed+'.manifest'
    z=json.loads(items0[k][0])
    z['source']['native']=a0.INDEX
    rel0['members'][k]['proof']=c0['anchors'][seed]=hand.fingerprint(z['source'])
    parts=[[x['start'],x['rows'],x['physical_sha256'],x['bytes_sha256'],x['full_sha256']]
           for x in r.core.lines(items0[seed+'.index'][0])]
    z['footer_sha256']=c0['ledgers'][seed]['footer_sha']=hand.sha(hand.raw(dict(
        source=z['source'],parts=parts,stream_sha256=z['stream_sha256'],bytes=z['bytes'])))
    items0[k]=(hand.raw(z),)
    c0['ledgers'][seed]['manifest_sha']=rel0['members'][k]['content']=hand.sha(items0[k][0])
rel0['close']=a0.CLOSE_IDENT=hand.fingerprint(c0)
rel0['view']=b.recipe(r,a0)
armed=False
attempts=[]
def audit(event,args):
    if armed and (event in ('open','os.scandir','os.listdir','subprocess.Popen','os.system') or event.startswith('socket.')):
        attempts.append(event)
        raise RuntimeError('unexpected-external-access')
sys.addaudithook(audit)
def exercise(change,expected,count):
    global armed
    a,c,items,d=map(deepcopy,(a0,c0,items0,rel0))
    if change=='route':d['view']=r.view_digest(v0)
    if change=='schema':d['schemas']['history'].append('not_registered')
    if change in b.PROOF:d['members'][change]['proof']=hand.sha(b'foreign report')
    if change=='cache-byte':items['cache']=(items['cache'][0].replace(b'cached',b'Cached',1),)
    if change=='independent':a.REFERENCE=hand.sha(b'foreign reader')
    if change=='readback':c['ledgers']['20261008']['readback_sha']=d['members']['20261008.stream']['proof']=hand.sha(b'foreign readback')
    if change=='generation':d['view']=hand.sha(b'foreign version')
    k=hand.Toy(items,'')
    raw=hand.raw(d)
    call=r._once(lambda:b.drive(r,k,a,c,raw,hand.sha(raw),k.identity,k.fetch))
    result='ok'
    armed=True
    try:
        pr,view=call()
    except ValueError as ex:
        result=str(ex)
    finally:
        armed=False
    eq(change,result,expected)
    eq(change+' ordered opens',k.fetched==list(m.MEMBERS[:count]),True)
    if count==0:eq(change+' metadata',len(k.metadata),0)
    if expected=='ok':
        eq('external independent View',v0==view==pr.view and v0 is not view and pr.view is not view,True)
        eq('independent folds',all(x.fold==i%5 for group in pr.cell.records for i,x in enumerate(group)),True)
        eq('original keys survive consumer',link.adapt(ctx,pr,view)[1].axis==v0.axis,True)
        eq('one physical fetch per role',len(set(k.fetched))==12 and k.audited,True)
    try:
        call()
    except ValueError as ex:
        eq(change+' second attempt',str(ex),'consumed')
    else:
        raise AssertionError('reused')
for case in [('route','view-method',0),('schema','full-schema',0),('native','shared-proof',0),
             ('cache','shared-proof',0),('features','shared-proof',0),('cache-byte','axis-bytes',2),
             ('independent','view-method',0),('readback','independent-B4',2),('generation','view-method',0),
             ('nominal','ok',12)]:
    exercise(*case)
eq('unexpected I/O during in-memory drive',attempts,[])
print('DENSE SAME-BATCH VIEW DELTA PASS, SYNTHETIC ONLY')
