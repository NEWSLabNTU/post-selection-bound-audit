"""29M verifier, offline only. One changed input per negative."""
import sys
import hashlib
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE.parents[1]
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'
sys.pycache_prefix = str(HERE / 'unused-local-cache')
sys.path.insert(0,str(HERE))
import numpy as np
import numpy.random
import psutil
import fixture_m as toy
import dense_m as dm


def check(label, got, expected):
    print(label, 'observed=', got, 'expected=',expected, flush=True)
    if got != expected:
        raise AssertionError(label)


def close(actual, expected):
    # Bound only for the independent scalar-vs-matrix hand calculation.
    return bool(np.allclose(actual, expected, rtol=0., atol=1.e-10))


CASES = [["route","scope"],["cell","scope"],["edition","scope"],["view","scope"],["external","member-set"],["missing","member-set"],["provenance","member-source"],["foreign","member-source"],["raw","first-read"],["mixed","member-type"],["tags","seed-order"],["seed","manifest"],["trial","origin"],["checkpoint","origin"],["batch","origin"],["window","span"],["start","span"],["physical","parts"],["physical-all","physical"],["key","key"],["slice","slice"],["tail","manifest"],["ordinal","A3 ordinal"],["tie","A4 first max"],["nan","A4 finite"],["fold","fold"],["history","history-order"],["pool","history-order"],["pose","physical"],["anchor","native"],["actor","roster"],["row-count","roster"],["index","indices"],["support","coverage"],["speed","speed"],["context","context"],["order","axis"],["lexical","order-sha"],["fold-seal","fold-sha"],["anchor-pin","anchors"],["b4","B4"],["old","history-fields"],["truth","history-subfields"],["target","history-fields"],["duplicate","duplicate-key"],["world","world"],["repeat","consumed"],["prior-name","name"],["prior-view","view"]]
SHALLOW = set('route cell edition view external missing provenance foreign raw mixed tags order lexical fold-seal anchor-pin'.split())


def bad(name, base, src):
    if name == 'prior-view':
        return dm.world.link.bind_view(src.cell, src.view)
    if name == 'prior-name':
        return dm.intake.project(dict(cell='DenseTNT',axis=src.cell.keys,columns=src.cell.columns,seeds=()))
    if name in ('repeat','world'):
        return src.bank('AB' if name=='repeat' else 'other')
    if name not in SHALLOW:
        return dm.project(*toy.sample(name))
    ref, files = base
    ref = dict(ref, members=ref['members'].copy())
    files = files.copy()
    if name == 'route': ref['scope']='live'
    if name == 'cell': ref['model']='different'
    if name == 'edition': ref['edition']='A'
    if name == 'view': ref['view']='F0-36-weight6'
    if name == 'external': files['extra']=b''
    if name == 'missing': files.pop('20261008.index')
    if name == 'tags': ref['ledgers']=ref['ledgers'][::-1]
    if name == 'order': ref['axis']=ref['axis'][::-1]
    if name == 'lexical': ref['order_sha']=toy.tagged('other-order')
    if name == 'fold-seal': ref['folds']=toy.tagged('other-folds')
    if name == 'anchor-pin': ref['anchors']=(toy.tagged('other-anchor'),)+ref['anchors'][1:]
    if name == 'raw': files['features']=b'!'+files['features'][1:]
    if name == 'mixed': files['features']=object()
    a,b,c = ref['members']['native']
    if name == 'provenance': ref['members']['native']=(a,'mixed',c)
    if name == 'foreign': ref['members']['native']=(toy.tagged('other'),b,c)
    return dm.project(ref,files)


def confirm(result):
    src, draws, pairs = result
    cell, view = src.cell, src.view
    keys = tuple(toy.NAMES[j] for j in toy.EVAL)
    check('types', (type(cell) is dm.intake.Cell, type(view) is dm.world.link.View), (True, True))
    check('model-view',(cell.name,view.cell,view.name,len(cell.columns)),('DenseTNT','DenseTNT','F0-29',29))
    check('window-axis',(cell.keys==keys==view.axis,cell.live),(True,(2,3,4)))
    check('folds',tuple(x.fold for x in cell.records[0]),toy.EVAL)
    check('draws', (draws.shape, draws.flags.writeable, np.array_equal(draws, np.random.Generator(
              np.random.PCG64(20261115)).integers(0,5,size=(2000,5),dtype=np.int64))), ((2000,5),False,True))
    check('groups',len(cell.records),3)
    for si, group in enumerate(cell.records):
        check('coverage-'+str(si),len(group),5)
        for k,(j,r) in enumerate(zip(toy.EVAL,group,strict=True)):
            native, x, pos, identities, d = toy.expected(si,j)
            check(f'group{si}-evaluation{k} keys-fold-positions-pairs-S0-delta-F029-lock',
                  (type(r) is dm.intake.Item, r.key==keys[k],r.fold==j, r.positions==pos,r.actions==identities,
                   close(r.native,native*1000.),close(r.delta,d*1000.),close(r.x,x),
                   all(not item.flags.writeable for item in (r.native,r.delta,r.x))), (True,)*9)
    check('before06',close(src.s0,np.stack([toy.expected(0,j)[0] for j in toy.EVAL])),True)
    check('inactive', (tuple(src.place[:2]), not np.any(src.A[:2]),not np.any(src.B[:2])),
          ((-1,-1),True,True))
    check('active',all(0<=src.place[k]<len(cell.records[0][k].actions) and
                        close(src.B[k]*1000.,cell.records[0][k].delta[src.place[k]]) for k in cell.live),True)
    check('direct-axis', (np.all(src.A[:,:,0]==0),close(abs(src.A[list(cell.live),:,1]).mean(1),.03)),(True,True))
    check('banks',tuple(code for code,_ in pairs),('AB','none','A','B'))
    for code, bundle in pairs:
        check(code+' single bank',len(bundle),3)
        for k, (key,pin,y) in enumerate(bundle[0]):
            expect=src.s0[k]+src.e[k]
            if code in ('AB','A'): expect=expect+src.A[k]
            if code in ('AB','B'): expect=expect+src.B[k]
            want=expect.astype(np.float32).astype(np.float64)*1000.
            check(code+' target-by-reference-'+str(k),
                  (key==keys[k],pin==view.pins[k],np.array_equal(y,want),not y.flags.writeable,
                   all(rows is bundle[0] and rows[k][2] is y for rows in bundle)),(True,)*5)
    return src


active = False
attempts = []
def audit(event,args):
    if active and (event in {'open','os.listdir','os.scandir','os.system','os.chdir','os.remove',
                             'os.rename','os.mkdir','os.rmdir','os.truncate','os.putenv'} or
                   event.startswith(('subprocess.','socket.','shutil.','os.exec','os.spawn'))):
        attempts.append(event)
        raise RuntimeError('unexpected I/O: '+event)


def run():
    global active
    print('stack',sys.version.split()[0],np.__version__,psutil.__version__,flush=True)
    check('one-copy', dm.world.link.shared is dm.intake.shared, True)
    base = toy.sample()
    sys.addaudithook(audit)
    calls=[]
    watched={dm.intake.shared.__code__:'shared',dm.world.signals.__code__:'signals',
             dm.world.link.paired_h.schedule.__code__:'schedule', dm.r9.block.__code__:'block',
             dm.world.noise.__code__:'noise',dm.r9.r.prepare_scene.__code__:'prepare'}
    guarded = {dm.project.__code__,dm.basis.__code__,dm.Source.bank.__code__}
    def profile(frame,event,arg):
        global active
        if frame.f_code in guarded:
            if event=='call': active=True
            if event=='return': active=False
        if event=='call' and frame.f_code in watched:
            calls.append(watched[frame.f_code])
    report={}
    sys.setprofile(profile)
    try:
        # The standard measurement wrapper is outside the pure projection check.
        result = dm.measured(*base, report)
    finally:
        sys.setprofile(None)
    check('positive original calls',tuple(calls.count(x) for x in
             ('block','prepare','signals','noise','schedule','shared')), (15,15,1,5,1,4))
    labels=('total','read','project-and-draw','AB/generate','none/generate','A/generate','B/generate')
    check('meter-labels',tuple(report['stages']),labels)
    for label in labels:
        it=report['stages'][label]
        check('meter-'+label,(it['status'],it['seconds']>=0,it['samples']>0,it['tree_peak_rss_bytes']>0),
              ('ok',True,True,True))
    print('synthetic total seconds', report['stages']['total']['seconds'],
          'peak sampled RSS bytes',report['stages']['total']['tree_peak_rss_bytes'],
          'expected=nonnegative time and positive sampled bytes')
    src=confirm(result)
    print('SYNTHETIC POSITIVE PASS',flush=True)
    active=True
    try:
        for name, reason in CASES:
            try:
                bad(name,base,src)
            except ValueError as error:
                observed=str(error)
            else:
                observed='NOT_REJECTED'
            check('one-field-'+name,observed,reason)
    finally:
        active=False
    check('unexpected audited events, selected pure functions and negative calls',len(attempts),0)
    print('SINGLE FAULTS PASS',len(CASES))
    print('DENSE P12 ADAPTER PASS')


if __name__ == '__main__':
    run()
