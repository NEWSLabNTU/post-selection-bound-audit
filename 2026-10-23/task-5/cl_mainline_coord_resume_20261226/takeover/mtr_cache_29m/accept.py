"""PC acceptance, no arguments. All fixtures created within this attempt."""
import sys
import os
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone, timedelta
import numpy as np

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
CODE = T5 / 'cl1332_mtr_nuplan_118/exec/heldout_chain/join_r2/code'
SOURCE = HERE / 'records' / 'demo'
assert len(sys.argv) == 1 and __debug__ and not SOURCE.exists()
print('PC local', datetime.now(timezone(timedelta(hours=8))).isoformat(), sys.version, np.__version__)


def check(name, got, want):
    print(name, 'observed', repr(got), 'expected', repr(want), flush=True)
    assert got == want, name


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def refuse(name, thunk, why, kind=ValueError):
    try:
        thunk()
    except kind as err:
        check(name + ' ' + kind.__name__, why in str(err), True)
        print('  reason', str(err).replace(str(SOURCE), 'demo'), 'expected contains', why)
    else:
        check(name, 'accepted', 'refused')


gov = T5 / 'cl_mainline_mtr_nuplan_heldout_20261225'
d = gov / 'DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md'
claim = gov / ('CLAIMS_' + d.stem + '_2.txt')
check('directive', digest(d), '730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1')
check('receipt', digest(claim), 'facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69')
check('filled', claim.read_text(encoding='utf8').splitlines()[1], 'draft sha256 after fill: ' + digest(d))
check('last', claim.read_text(encoding='utf8').splitlines()[-1], 'RESULT: PASS')
for name, pin in {
    'join_mtr.py': 'f95ae347b719480fb94897030a7b4099864e3919fe457c85409745017ddfea75',
    'wfledger/__init__.py': '1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782',
    'wfledger/ledger.py': 'feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567',
    'wfledger/storage.py': '3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65',
    'wfledger/history.py': '14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f'
}.items():
    check('source ' + name, digest(CODE / name), pin)
check('adapter', digest(HERE / 'cache.py'), '6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418')
sys.path[:0] = [str(CODE), str(HERE)]
import join_mtr as join
from wfledger.ledger import Ledger, action_rows, batch_slices, Prediction
from wfledger.storage import canonical, digest as h, json_new, npz_new
from cache import CachedLedger, stage, budget, UNIT, same
SOURCE.mkdir(mode=0o700)
check('action unit', UNIT, 64*30*2*4 + 64*4 + 7)


def invent(seed, mode):
    directory = SOURCE / (mode + str(seed))
    path = directory / 'index'
    path.mkdir(parents=True)
    (directory / 'w').mkdir()
    head = dict(schema='cl829-mtr-index-v1', store='full', K=31, slots=32, queries=64,
                packing=mode, batch_size=128 if mode == 'formal' else 1, model={'seed':seed})
    json_new(path / 'HEADER.json', head)
    windows = []
    for j, (occupied, outside) in enumerate([(0,0),(3,0),(31,2)]):
        slots = ['ego'] + [f'obj{i}' for i in range(occupied)] + [None] * (31-occupied)
        pool = [f'candidate{i}' for i in range(outside)]
        acts = action_rows(slots, pool)
        key = dict(recording_id='demo', anchor_us=50000*j, center_id='ego')
        wid = h(canonical(key))
        filename = 'w/' + wid[:24] + '.npz'
        target = directory / filename
        c = len(acts)
        rng = np.random.default_rng(seed+j)
        traj = rng.normal(size=(c,64,30,2)).astype('f4')
        traj[0,0,0,0] = -0.0
        if mode == 'certificate':
            traj[-1,-1,29,1] = np.float32(-13)
        prob = np.zeros((c,64), dtype='f4')
        prob[:,63] = 1
        prob[0,0] = prob[0,63] = 0.5
        prob[0,2] = -0.0
        prob[-1,22] = np.float32(2**-23)  # preserve non-unit mass, no rescaling
        kept = np.tile(np.array([50,63,29,23,20,3],dtype='int16'),(c,1))
        kinds = np.array([{'S0':0,'D':1,'R':2}[x['kind']] for x in acts], 'i2')
        npz_new(target, dict(traj=traj, probs=prob, top1=np.argmax(prob,1).astype('i8'), kept_ids=kept,
                             kept_traj=traj[np.arange(c)[:,None], kept], a_type=kinds,
                             o_slot=np.array([x['slot'] for x in acts]), i_index=np.array([x['candidate'] for x in acts])))
        windows.append(dict(key=key, window_id=wid, file=filename, shard_sha256=digest(target), vehicle_day='demo',
                            actions=acts, slot_ids=slots, candidate_ids=pool,
                            input_sha256=[h(canonical([wid,x])) for x in acts],
                            batches=[list(pair) for pair in batch_slices(c,mode)]))
    json_new(path / 'INDEX.json', dict(header_sha256=digest(path / 'HEADER.json'), windows=windows))
    return path, digest(path / 'INDEX.json')


def compare(src, dst):
    check('metadata identical', (src.windows == dst.windows, src.header == dst.header, src.sha256 == dst.sha256), (True,)*3)
    hits = 0
    for w in src.windows:
        direct = src.read_predictions(w)
        saved = dst.read_predictions(w)
        for label, x, y in zip(['all64','probs','top1','ordered6','join_top1'],
                               [*direct, direct.kept, join.top1(direct)], [*saved, saved.kept, join.top1(saved)]):
            check(label, (x.shape, x.dtype.str, h(x.tobytes())), (y.shape, y.dtype.str, h(y.tobytes())))
        hits += len(saved[0])
    check('actions', hits, 1+4+32+62)
    check('tie outside six', (int(saved[2][0]),list(saved.kept[0])), (0,[50,63,29,23,20,3]))
    return hits


caps = 99 * UNIT
sizes = []
for seed in (20261006,20261007,20261008):
    base = None
    for mode in ('formal','certificate'):
        ix, pin = invent(seed, mode)
        dst = SOURCE / f'local-{seed}-{mode}'
        cid = stage(ix, pin, seed, mode, dst, caps, base)
        cached = CachedLedger(dst, cid, pin, seed, mode, base)
        original = Ledger(ix, pin)
        compare(original, cached)
        a = [(dst / name).stat().st_size for name in ('blocks.bin','INDEX.json','HEADER.json','receipt.json')]
        print('fixture actual encoded bytes, index, header, receipt', seed, mode, a)
        check('bounded payload', a[0] <= caps, True)
        if mode == 'formal':
            base = cached
        else:
            check('reference codec', any(row['codec']=='xor' for _,row in cached.desc.values()), True)
        sizes.extend(a)
print('fixture bytes', sum(sizes), 'files', len(sizes))
check('file count', len(sizes), 24)
raw = SOURCE / 'raw'
plain = stage(ix, pin, seed, mode, raw, caps, base, use_codec=False)
check('uncompressed bytes', (raw / 'blocks.bin').stat().st_size, caps)
compare(original, CachedLedger(raw, plain, pin, seed, mode, base))

refuse('no overwrite', lambda: stage(ix,pin,seed,mode,raw,caps,base), '', FileExistsError)
refuse('wrong index', lambda: stage(ix,'0'*64,seed,mode,SOURCE/'wrongindex',caps,base), 'JSON digest differs')
refuse('wrong role', lambda: stage(ix,pin,seed,'formal',SOURCE/'wrongmode',caps), 'ledger identity')
refuse('wrong seed', lambda: stage(ix,pin,seed-1,mode,SOURCE/'wrongseed',caps,base), 'ledger identity')
refuse('missing reference', lambda: CachedLedger(dst,cid,pin,seed,mode), 'reference digest')
refuse('wrong receipt', lambda: CachedLedger(dst,'0'*64,pin,seed,mode,base), 'JSON digest differs')
short = SOURCE / 'overspend'
refuse('raw short one byte', lambda: stage(ix,pin,seed,mode,short,caps-1,base,False), 'payload budget')
check('no completion on shortfall', (short/'receipt.json').exists(), False)
meta = cached.windows[-1]
changed = dict(meta, actions=[*meta['actions'][::-1]])
refuse('action order',lambda: cached.read_predictions(changed),'metadata mismatch')
changed = dict(meta, input_sha256=['f'*64]+meta['input_sha256'][1:])
refuse('input id',lambda: cached.read_predictions(changed),'metadata mismatch')
pred = cached.read_predictions(meta)
for idx in range(4):
    t,p,top,k = [x.copy() for x in (*pred,pred.kept)]
    if idx == 0:
        t[0,0,0,0] = 0.0
    elif idx == 1:
        p[0,2] = 0.0
    elif idx == 2:
        top[0] = 63
    else:
        k[0] = k[0,::-1].copy()
    other = Prediction((t,p,top))
    other.kept = k
    refuse(f'field {idx}', lambda: same(pred, other), 'prediction differs field ' + str(idx))
# A private, previously unused copy of the local payload with a bit changed.
damaged = SOURCE / 'damaged'
damaged.mkdir()
for name in ('blocks.bin','HEADER.json','INDEX.json','receipt.json'):
    data = (dst / name).read_bytes()
    if name == 'blocks.bin':
        data = bytes([data[0]^1])+data[1:]
    with (damaged / name).open('xb') as f:
        f.write(data)
refuse('bitflip', lambda: CachedLedger(damaged,cid,pin,seed,mode,base),'packed digest')
# Arithmetic on counts in estimate.py. Not measurements.
C,N=4975485,4817
GiB=2**30
trip = C*6
raw6 = sum([trip*64*30*2*4,trip*64*4,trip*7])
check('raw6', raw6, trip*UNIT)
print('raw component bytes',trip*15360,trip*256,trip*7,'one ledger', C*UNIT,'six',raw6)
print('duplicate kept bytes excluded',trip*6*30*2*4)
print('top1 RAM plus offsets',trip*30*2*4,6*(N+1)*8)
print('v2 six scalar columns',trip*6*8,'n6 per action',trip*8,'n6 two per window',6*N*2*8)
print('v3 planning per action extra column',trip*8,'per window extra column',6*N*8)
# An example third destination. Extra figures are explicit planning allowances only.
gib=2**30
payload = [C*UNIT]*6
index_receipt = [3*gib]*6
files = payload+index_receipt
other=0
extra=32*gib
margin=16*gib
block=4096
rounded = sum(x+(-x)%block for x in files)
cut = rounded + other + extra + margin
inode_alloc = 4096
def limit(free, inodes):
    return budget(files, block, free, other, extra, margin, inodes, inode_alloc-len(files))
check('example rounded 512 GiB',limit(512*gib,inode_alloc), (cut,inode_alloc))
check('byte and inode boundary',limit(cut,inode_alloc),(cut,inode_alloc))
refuse('bytes -1',lambda: limit(cut-1,inode_alloc),'free bytes')
refuse('inodes -1',lambda: limit(cut,inode_alloc-1),'free inodes')
print('sample 512GiB spare after allowances',512*gib-cut)
home,evo=194055577600,166962868224
print('historical best case combined before overhead',home+evo,'gap',raw6-(home+evo))
print('example after two 46 GB other reservations',home-46000000000,evo-46000000000)
print('hypothetical compressed cap after 18+32+16GiB and two such reservations',home+evo-92000000000-66*gib)
print('done', datetime.now(timezone(timedelta(hours=8))).isoformat())
