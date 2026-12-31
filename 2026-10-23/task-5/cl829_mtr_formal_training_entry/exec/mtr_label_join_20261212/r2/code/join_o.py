"""29O supplementary outputs from the same label consumption as join_mtr."""
from core_n import j, S, need, feature, shift_origin, facts, retain, arm, support, physical
import numpy as np
from math import fsum
require, SYSTEMS, PACKINGS, j2 = need, S, j.PACKINGS, j.j2
action_key,replacements,choose,N,mean=j.action_key,j.replacements,j.choose,j.N,j.mean
NOTE=j.NOTE
_PAIR = ('pick/201', 'correct/201', 'pick/101', 'correct/101')


def rehearsal(argv, policy=None):
    """Keep the existing 29O caller on the same scorer as the released join."""
    need(not j2._JOB, 'active join')
    return j2.main(argv, policy=policy, rehearsal_only=True)


def prepare(windows, systems, formal, policy):
    """Receive CG exclusively from the verified r4 package, before opening labels."""
    speeds = {s: feature(windows,systems[s]) for s in S}
    need(all(np.array_equal(v,speeds[S[0]],equal_nan=True) for v in speeds.values()),'shared-speed')
    frozen = {s: [] for s in S}
    for s in S:
        for i,w in enumerate(windows):
            meta, ref = formal[s].windows[i], formal[S[0]].windows[i]
            need(meta['actions']==ref['actions'] and meta['input_sha256']==ref['input_sha256'],
                 'same physical actions and input identities')
            supplied = {} if policy is None else policy.get((s,w['window_id']),{})
            d = {tag:supplied[tag] for tag in _PAIR if tag in supplied}
            for tag,choice in d.items():
                need(choice.wid==w['window_id'] and choice.tag==tag.split('/')[0]
                     and (choice.row==0 or choice.row in replacements(meta))
                     and physical(meta,choice.row)==choice.key,'frozen window and action')
            frozen[s].append(d)
    j2._JOB['frozen'] = frozen
    return speeds


def reselect(pred, a, i, meta, y, draw, native, labels, ade, pack):
    t, _, top = pred
    P, C = native[i], shift_origin(a,i,native[i],pack)
    raw = j2.top1(pred)
    R = [(action_key(meta["actions"][j]), raw[j]) for j in replacements(meta)]
    cal = [(key, v-(a["S0"][i]-a["C_med"][i])) for key,v in R]
    modes = [(int(q),t[0,q].astype(np.float64)) for q in sorted(pred.kept[0])]
    acted = bool(a["S_acted"][i])
    ans = dict(H=choose(P,R,y)[0], H_nat=choose(P,modes,y)[0], H_C=choose(C,cal,y)[0],
               AM=choose(C,cal,y,True)[0] if acted else 0., outside=int(top[0]) not in pred.kept[0],
               draw=None, winners=None, H_prime=None, H_nat_prime=None, H_C_prime=None,
               AM_prime=None if acted else 0.)
    if draw is None:
        return ans
    require(len(draw)==N and all(d!=i and np.isfinite(ade[d]) and
            (ade[d]>0 or (pack=='certificate' and ade[d]==0)) for d in draw), "donor draw")
    # The formal index stream is fixed. None here means missing, never a new donor.
    values=[[],[],[],[]]
    keys=[]
    zero=[]
    absent=[]
    cal_scale=j2.ade(C,y)
    for pos,d in enumerate(draw):
        if ade[d]==0:
            # Zero direction is genuinely unobserved. With zero *recipient*
            # scale the target is the origin for every unit direction.
            zero.append(pos)
            yp=P if ade[i]==0 else None
            yc=C if cal_scale==0 else None
        else:
            e=native[d]-labels[d]
            yp=P-e*(ade[i]/ade[d])
            yc=C-e*(cal_scale/ade[d])
        def one(start,options,target,forced=False):
            if not options and not forced:return (0.,None)
            if target is None:return (None,None)
            return choose(start,options,target,forced)
        row=(one(P,R,yp),one(P,modes,yp),one(C,cal,yc),
             one(C,cal,yc,True) if acted else (0.,None))
        keys.append([key for _,key in row])
        for column,(amount,key) in enumerate(row):
            values[column].append(amount)
            if amount is None:absent.append((pos,column))
    ans.update(draw=draw,winners=keys)
    if zero:
        # (zero-based draw, menu column) disambiguates missing from abstention.
        ans.update(undefined_direction=tuple(zero),unavailable=tuple(absent))
    for name,seq in zip(('H_prime','H_nat_prime','H_C_prime','AM_prime'),values):
        ans[name]=None if any(x is None for x in seq) else mean(seq)
    return ans

def amounts(windows,valid,replace,streams):
    # Presence still depends on the formal draw alone. Aggregate missing values
    # on that exact support, without allowing a changed denominator.
    ans=support(windows,valid,replace,streams)
    if any(x and 'undefined_direction' in x for s in S for x in streams[s]):
        ans['direction_counts']={str(s):dict(
            recipients=sum(bool(x and 'undefined_direction' in x) for x in streams[s]),
            positions=sum(len(x.get('undefined_direction',())) for x in streams[s] if x),
            undefined_means={key:sum(bool(x and 'undefined_direction' in x and x[key] is None) for x in streams[s])
                             for key in ('H_prime','H_nat_prime','H_C_prime','AM_prime')})
            for s in S}
    return ans


def _item(rec, missing, key, fn):
    try:
        rec[key] = fn()
    except (ArithmeticError, ValueError, KeyError, IndexError, TypeError, OSError, MemoryError) as exc:
        missing[key] = type(exc).__name__


def _one(i):
    import cg_n
    import compare_n as comp

    job = j.j2._JOB
    pack, s, a, native, ade, draws, z0, offsets, priv, errors, n6 = job['supplement']
    led = job['ledgers' if pack == 'formal' else 'certificates'][s]
    meta = led.windows[i]
    if not job['valid'][i]:
        return None, {}, {'window': 'invalid_label'}
    data, missing = {}, {}
    try:
        pred = led.read_predictions(meta)
        y = job['y'][i]
        z = z0[:, offsets[i]:offsets[i+1]]
        def add(k, fn):
            _item(data, missing, k, fn)
        add('actions', lambda: retain(meta, pred, y, z))
        add('sse_mm2', lambda: fsum(float(v)**2 for v in ((native[i]-y)*1000).flat))
        if pack == 'formal':
            add('facts', lambda: facts(a, i))
        for name in j2.ARM_ORDER:
            if name not in errors:
                missing[name] = 'unavailable'
            else:
                add(name, lambda: arm(a, i, meta, name, errors[name][i]))
        def n6_start():
            if n6 is None:
                return j.n6_at(a, i, meta, j2.top1(pred), y, z[4])
            gains = {r:float(n6['gain_mm'][offsets[i]+r]) for r in replacements(meta)}
            if not a['N6_acted'][i]:
                base = j2.ade(a['C_med'][i],y)
                need(all(g.hex()==float(base-z[4,r]).hex() for r,g in gains.items()),'N6 start')
            return dict(gain_mm=gains, best_mm=float(n6['best_mm'][i]), chosen_mm=float(n6['chosen_mm'][i]))
        add('n6_start', n6_start)
        if draws is not None:
            add('donor', lambda: reselect(pred, a, i, meta, y, draws[i], native, job['y'], ade, pack))
        else:
            missing['donor'] = 'draws_failed'
        for tag in _PAIR:
            if tag not in job['frozen'][s][i]:
                missing[tag] = 'unavailable'
            else:
                add(tag, lambda: cg_n.metric(job['frozen'][s][i][tag], meta, pred, y, pack == 'formal'))
        def effects():
            t = comp.rows({k: data.get(k, {}).get('top1_ade_mm') for k in ('S', *j2.CG_KEYS, *_PAIR)})
            comp.identity(t)
            return {k: None if v is None else float(v) for k,v in t.items()}
        add('effects', effects)
        ref = priv.write(f'supplement/{pack}/{s}/{i}.json',
                         dict(window_id=meta['window_id'], items=data, missing=missing))
        # The parent needs no action table, per-draw winners or per-swap vector.
        if 'donor' in data:
            data['donor'].pop('winners', None)
            data['donor'].pop('unavailable', None)
        if 'n6_start' in data:
            data['n6_start'].pop('gain_mm', None)
        return ref, {k: data[k] for k in ('donor','n6_start','C-med','N6','S','effects') if k in data}, missing
    except Exception as exc:
        return None, {}, {'window': type(exc).__name__}


def _tables(windows, valid, replace, rows, errors):
    import compare_n as comp

    ix = np.flatnonzero(valid)
    eligible = [windows[i] for i in ix]
    streams = {s: [r.get('donor') for r in rows[s]] for s in j.SYSTEMS}
    out = {}
    _item(out, errors, 'donor', lambda: amounts(windows, valid, replace, streams))

    def summarize(name, get, fn):
        def make():
            if fn is j.table:
                return fn(windows, {s: [get(rec) for rec in rows[s]] for s in j.SYSTEMS})
            return fn(eligible, {s: [get(rows[s][i]) for i in ix] for s in j.SYSTEMS})
        _item(out, errors, name, make)

    for k in ('chosen_mm', 'best_mm'):
        summarize(k, lambda r: r.get('n6_start', {}).get(k), j.table)
    for k in ('weighted_ade_mm', 'minade_mm', 'top1_endpoint_3s_mm'):
        for base, new in (('C-med','N6'), ('N6','S')):
            def gain(r):
                b, t = [r.get(tag, {}).get(k) for tag in (base, new)]
                return None if b is None or t is None else b-t
            summarize(f'{k}/{new}-{base}', gain, j.table)
    for k in comp.PAIR_LINES:
        summarize(k, lambda r: r.get('effects', {}).get(k), comp.summarize)
    return out


def _supplement(priv, seal, files, speeds, packings, workers, n6_files, controls, mode):
    job = j.j2._JOB
    windows, valid = job['windows'], job['valid']
    n = len(windows)
    locked, refs, missing, tables = {}, {}, {}, {}
    root = priv.root / 'supplement'
    root.mkdir(mode=0o700, exist_ok=True)
    for pack in packings:
        (root / pack).mkdir(mode=0o700)
        rows = {}
        for s in j.SYSTEMS:
            a = job['systems'][s]
            store = job['top1'][pack][s]
            native = a['S0'] if pack == 'formal' else store.data[store.offsets[:-1]].astype(np.float64)
            rel = f'scores/{pack}_{s}.npz'
            key = f'{pack}/{s}'
            nrel = f'supplement/n6_start_{pack}_{s}.npz'
            j2.need(j2.sha_file(priv.root / rel) == files[rel], 'sealed scores')
            if nrel in n6_files:
                j2.need(j2.sha_file(priv.root / nrel) == n6_files[nrel], 'sealed N6')
            try:
                with np.load(priv.root / rel, allow_pickle=False) as arr:
                    z, offsets = arr['scalars'], arr['offsets']
                    fields = np.stack([arr[k] for k in j2.ARM_ERRORS],axis=-1)
                    errors = dict(zip(map(str,arr['arm_names']),fields))
                n6 = None
                if nrel in n6_files:
                    with np.load(priv.root / nrel,allow_pickle=False) as arr:
                        need(np.array_equal(arr['offsets'],offsets),'N6 action order')
                        n6 = {k:arr[k] for k in ('gain_mm','best_mm','chosen_mm')}
                ade = z[0, offsets[:-1]]
                if pack == 'formal':
                    _item(locked, missing, s, lambda: j.donor_draws(windows, speeds[s], valid, ade, s))
                job['supplement'] = pack, s, a, native, ade, locked.get(s), z, offsets, priv, errors, n6
                result = j.j2.fork_map(_one, range(n), workers)
                refs[key] = [h for h, _, _ in result]
                rows[s] = [r for _, r, _ in result]
                for i, (_, _, faults) in enumerate(result):
                    if faults:
                        missing[f'{key}/{i}'] = faults
            except Exception as exc:
                missing[key] = type(exc).__name__
                rows[s] = [{} for _ in range(n)]
            finally:
                job.pop('supplement', None)
        led = job['ledgers' if pack == 'formal' else 'certificates'][j.SYSTEMS[0]]
        replace = [bool(j.replacements(meta)) for meta in led.windows]
        errors = {}
        _item(tables, missing, pack, lambda: _tables(windows, valid, replace, rows, errors))
        tables.setdefault(pack,{}).update(controls[pack])
        if errors:
            missing[pack+'/tables'] = errors
    priv.write('supplement/INDEX.json', dict(label=j.NOTE, mode=mode, scores=seal,
                                           files=refs, tables=tables, missing=missing))
