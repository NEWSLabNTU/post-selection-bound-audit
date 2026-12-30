"""Tiny invented windows, independent R9 packing and expected T1 columns. No I/O."""
import hashlib
import json
import math
import struct

import numpy as np


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tagged(tag):
    return digest(('artificial-29m|' + tag).encode())


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()


def identity(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False).encode())


def lines(rows):
    return b''.join(compact(x) + b'\n' for x in rows)


def fold(w):
    return int.from_bytes(hashlib.sha256(('womd-fold-v1|' + w).encode()).digest(), 'big') % 5


def key(j):
    # Construct one synthetic name in each ordinary T1 fold.
    for k in range(500):
        name = 'fiction-' + 'zbañk'[j] + '-' + str(k)
        if fold(name) == j:
            return name
    raise AssertionError("missing test fold")


SEEDS = (20261006, 20261007, 20261008)
NAMES = tuple(key(j) for j in range(5))
EVAL = (3, 1, 4, 2, 0)
LEX = (3, 1, 0, 4, 2)
SIZE = (125, 5, 94, 5, 125)
COUNT = (2, 0, 1, 0, 2)
INDICES = (90, 20, 70, 5, 40)
BATCH = tagged("one-batch")


def scene(j):
    slots = [71] + list(range(69, 38 if COUNT[j] else 67, -1))
    return dict(window_id=NAMES[j], scenario_id=NAMES[j], roster=slots,
                outside=[909, 84][:COUNT[j]], sdc_id=71, anchor=20,
                pose=[100.0+j, -50.0, math.pi/2 if j == 2 else 0.0], actions=SIZE[j])


def history(j):
    r = scene(j)
    return dict(id=NAMES[j], fold=j, speed=3.0+j, context=[j-i for i in range(18)],
                N=len(r['roster'])-1+COUNT[j], L=COUNT[j], eligible_context=bool(COUNT[j]),
                history=dict(slot_ids=r['roster'], cand_ids=r['outside']))


def physical(row):
    s, outs = row['roster'], row['outside']
    yield ('S0', s, None, None)
    for i, actor in enumerate(s[1:], 1):
        yield (f'D:{i}', [k for k in s if k != actor], actor, None)
    for i, actor in enumerate(s[1:], 1):
        for j, other in enumerate(outs):
            yield (f'R:{i}:{j}', [k for k in s if k != actor]+[other], actor, other)
    for i, actor in enumerate(s[1:], 1):
        yield (f'O:{i}', [k for k in s if k != actor]+[actor], actor, actor)


def geometry(seed_number, j, action):
    modes = np.arange(6)[:, None]
    t = np.arange(1, 31)[None, :]
    origin_x, origin_y, theta = scene(j)['pose']
    u = origin_x + seed_number + (t+2*modes+j)/8 + action/64
    v = origin_y - seed_number + (2*t-modes)/8 - action/32
    xy = np.stack((u, v), axis=2)
    dx, dy = u-origin_x, v-origin_y
    local = np.stack((dx*math.cos(theta)+dy*math.sin(theta),
                      -dx*math.sin(theta)+dy*math.cos(theta)),axis=2)
    # Independent, scalar expression for checking returned coordinates.
    return xy, local


def expected(si, j):
    raw, local = geometry(si, j, 0)
    s = scene(j)
    h = history(j)
    base = h['context'] + [h['N']/100, h['L']/100, h['speed']]
    coords = list(local[1,9])+list(local[1,19])+list(local[1,29])
    spread = list(local[:,29,:].std(0))
    physical_rows = tuple(range(32,32+31*COUNT[j])) if COUNT[j] else ()
    pairs = tuple((old, new) for old in s['roster'][1:] for new in s['outside'])
    changes = np.array([geometry(si,j,i)[1][1]-local[1] for i in physical_rows])
    return (local[1], np.array(base+coords+spread), physical_rows, pairs,
            changes.reshape(-1,30,2))


def pack(si, fault):
    seed = SEEDS[si]
    ck = tagged('weight-'+str(seed))
    attempt = 'invented-B-'+str(si)
    folder = tagged('footer-'+str(seed))
    source = dict(batch=BATCH, checkpoint_sha256=ck, attempt=attempt)
    physical_digest = hashlib.sha256()
    reference = hashlib.sha256()
    index, parts, chunks = [], [], []
    start = 0
    for j, w in enumerate(NAMES):
        row = scene(j)
        poses = row['pose']
        keys = hashlib.sha256()
        window_keys = hashlib.sha256()
        blocks = []
        for pos, (label, used, old, new) in enumerate(physical(row)):
            legacy = [w, 71, 20, label, used, old, new]
            keys.update((json.dumps(legacy, separators=(',',':')) + '\n').encode())
            fields = ['DenseTNT', seed, ck, w, w, 71, 20, poses, label, used, old, new]
            key_id = hashlib.sha256(compact(fields)).digest()
            physical_digest.update(key_id)
            window_keys.update(key_id)
            xy, local = geometry(si, j, pos)
            # The second and third candidates tie. Top is zero based.
            scores = np.array([-3.,0.,0.,-1.,-1.,-4.])
            top, ordinal = 1, start+pos
            if pos == 0:
                rotation = np.array([[math.cos(poses[2]), -math.sin(poses[2])],
                                     [math.sin(poses[2]), math.cos(poses[2])]])
                z = (xy-poses[:2]) @ rotation
                reference.update(w.encode()+z.tobytes())
                if COUNT[j]:
                    h = history(j)
                    base = h['context'] + [h['N']/100, h['L']/100, h['speed']]
                    point = [*z[1,9],*z[1,19],*z[1,29],*np.std(z[:,-1,:],axis=0)]
                    wt = np.exp(scores)
                    wt /= wt.sum()
                    reference.update(np.array(base+point).tobytes())
                    reference.update(np.array(base+list(wt)+[0.]+point).tobytes())
            if si == 1 and j == 0 and pos == 33:
                if fault == 'tie': top = 2
                if fault == 'ordinal': ordinal -= 1
                if fault == 'nan': xy[2,28,0] = float('nan')
            blocks.append(struct.pack('<IB',ordinal,top)+xy.astype('<f8').tobytes()+scores.astype('<f8').tobytes())
        block = b''.join(blocks)
        chunks.append(block)
        part = (start,len(blocks),window_keys.hexdigest(),digest(block),tagged(f'full-{seed}-{j}'))
        parts.append(part)
        index.append(dict(window_id=w,start=start,rows=len(blocks),key_sha256=keys.hexdigest(),
                          physical_sha256=part[2],bytes_sha256=part[3],full_sha256=part[4]))
        start += len(blocks)
    if si == 1:
        if fault == 'key': index[0]['key_sha256'] = tagged('wrong-key')
        if fault == 'physical': index[0]['physical_sha256'] = tagged('wrong-physical')
        if fault == 'start': index[0]['start'] += 1
        if fault == 'window': index[0]['window_id'] = NAMES[2]
        if fault == 'slice': index[0]['bytes_sha256'] = tagged('wrong-slice')
        if fault == 'tail': chunks[-1] += b'x'
    ix = lines(index)
    wire = b''.join(chunks)
    manifest = dict(model='densetnt',seed=seed,file=f'densetnt_{seed}_first30.bin',
                    source=source,stream_sha256=digest(wire),index_sha256=digest(ix),bytes=len(wire),
                    rows=start,row_bytes=2933,windows=5,footer_sha256=folder)
    proof = dict(seed=seed,checkpoint=ck,attempt=attempt,footer_sha=folder,
                 physical=physical_digest.hexdigest(),parts=tuple(parts),S0_F0_sha=reference.hexdigest())
    if si == 1:
        if fault == 'trial': source['attempt'] = 'other'
        if fault == 'checkpoint': source['checkpoint_sha256'] = tagged('wrong-weight')
        if fault == 'batch': source['batch'] = tagged('different')
        if fault == 'seed': manifest['seed'] += 1
        if fault == 'b4': proof['S0_F0_sha'] = tagged('different-F0')
        if fault == 'physical-all': proof['physical'] = tagged('wrong-global')
    return proof, (compact(manifest), ix, tuple(chunks))


def sample(fault=''):
    ns = [scene(j) for j in range(5)]
    cs = [dict(window_id=w,scenario_id=w,status='cached',superset_index=INDICES[j])
          for j,w in enumerate(NAMES)]
    hs = [history(j) for j in range(5)]
    if fault == 'fold': hs[1]['fold'] = 2
    if fault == 'history': hs[1]['history']['slot_ids'].reverse()
    if fault == 'pool': hs[0]['history']['cand_ids'].reverse()
    if fault == 'pose': ns[0]['pose'][1] += 1.
    if fault == 'anchor': ns[0]['anchor'] = 19
    if fault == 'actor': ns[0]['outside'][1] = 71
    if fault == 'row-count': ns[2]['actions'] -= 1
    if fault == 'index': cs[0]['superset_index'] = 70
    if fault == 'support': hs.pop()
    if fault == 'speed': hs[0]['speed'] = -1.
    if fault == 'context': hs[1]['context'].append(0)
    if fault == 'old': hs[0]['action_ade'] = None
    if fault == 'truth': hs[2]['history']['label'] = None
    if fault == 'target': hs[0]['target'] = None
    members = dict(native=lines(ns), cache=lines(cs[::-1]), features=lines(hs[2:]+hs[:2]))
    if fault == 'duplicate':
        members['features'] = members['features'].replace(b'{"id":',b'{"id":"extra","id":',1)
    records = []
    for si,seed in enumerate(SEEDS):
        proof, data = pack(si,fault)
        records.append(proof)
        for key_, value in zip(('manifest','index','stream'),data):
            members[f'{seed}.{key_}'] = value
    pins = {k:(BATCH, 'independent-no-label', digest(v if type(v) is bytes else b''.join(v)))
            for k,v in members.items()}
    plan = dict(scope='29M-synthetic',model='DenseTNT', edition='B', view='F0-29', batch=BATCH,
                members=pins, ledgers=tuple(records), axis=tuple(NAMES[j] for j in EVAL),
                order_sha=identity([[NAMES[j],INDICES[j],LEX[j]] for j in EVAL]),
                folds=identity([[NAMES[j],j] for j in EVAL]),
                anchors=tuple(identity([NAMES[j],71,20,ns[j]['pose']]) for j in EVAL))
    return plan,members
