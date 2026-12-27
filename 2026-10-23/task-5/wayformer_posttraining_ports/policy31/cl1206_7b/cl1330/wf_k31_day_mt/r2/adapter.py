"""Private WF31 arithmetic adapter. No reader, files, credentials or release.
The trusted caller binds stage_pair and all other prelabel commitments, seals
the returned bytes before its own single join and passes the original digest.
"""
import hashlib
import json
from decimal import Decimal

DELTA = Decimal('2.4881979157507845')
from . import day_bands as day, postlabel_analysis as pa, stat_inference as stat


def need(ok):
    if not ok:
        raise day.IntegrityError("WF31 staging mismatch")


def enc(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'), sort_keys=True,
                      allow_nan=False).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def matches(src, recording):
    def pick(entry, rec=None):
        ids = entry['selected']
        n = int(entry['requested'])
        deficit = max(0, n - int(entry['available']))
        need(deficit == entry['shortfall'] and (ids is None) == bool(deficit))
        if ids is None:
            return set(), False
        need(len(ids) == n)
        ids = set(map(int, ids))
        need(len(ids) == n and all(0 <= i < len(recording) and
             (rec is None or recording[i] == rec) for i in ids))
        return ids, True
    yield 'system', pick(src['system'])
    need(set(src['recordings']) == set(recording))
    assigned, complete = set(), True
    for rec, x in src['recordings'].items():
        hits, ok = pick(x, rec)
        assigned.update(hits)
        complete &= ok
    need(complete == bool(src['recording_match_available']))
    yield 'recording', (assigned, complete)


def menu(w, L):
    """Use ledger row indices, never a re-ranked menu."""
    slots = [o for o, key in enumerate(w['slot_ids']) if o and key is not None]
    need(len(w['slot_ids']) == 32 and len(w['candidate_ids']) == L >= 0)
    need(not L or slots == list(range(1, 32)))
    actual = [(a['kind'], a['slot'], a['candidate']) for a in w['actions']]
    need(actual == [('S0', -1, -1)] + [('D', o, -1) for o in slots] +
         [('R', o, i) for o in slots for i in range(L)])
    return {o: j for j, o in enumerate(slots, 1)}, range(1+len(slots), len(actual))


def member(meta, windows, a, ref):
    recording = [r['recording'] for r in meta]
    selections, missing = {}, []
    for arm in ('N6', 'S'):
        for domain, (selected, ok) in matches(a['W_'+arm], recording):
            name = 'W-'+arm+'-'+domain
            selections[name] = selected
            if not ok:
                missing.append(name)
    rows, offset = [], 0
    need(len(windows) == len(meta))
    need(set(ref) <= {'P_del','G_direct'})
    for item in ref.values():
        need(len(item['acted']) == len(item['slot']) == len(meta))
    for j, (r, w) in enumerate(zip(meta, windows)):
        rec, anchor, center = json.loads(r['key'])
        need(w['key'] == dict(recording_id=rec, anchor_us=anchor, center_id=center))
        need(rec == recording[j] and r['day'] == w['vehicle_day'])
        L = int(r['excess'])
        need(L == r['excess'])
        band = -1 if not L else int(L > 19)+int(L > 44)
        need(a['cells']['L_band'][j] == band)
        dels, swaps = menu(w, L)
        act = bool(a['S']['acted'][j])
        b = int(a['S']['ungated_row'][j])
        need(bool(a['A_S']['acted'][j]) == act)
        need(list(a['A_S']['menus'][j]) == (list(swaps) if act else []))
        need(not act or b in swaps)
        arms = {k:k for k in ('S0','C-med','N6','M1','M2')}
        arms['S'] = 'b:%d'%b if act else 'C-med'
        for name, chosen in selections.items():
            arms[name] = 'C-med'
            if j in chosen:
                if name.startswith('W-S-'):
                    need(b in swaps)
                    arms[name] = 'b:%d'%b
                else:
                    need(L > 0)
                    arms[name] = 'n6u'
        need(L or not (act or a['N6']['acted'][j]))
        row = {k:r[k] for k in ('key','city','recording','date','vehicle')}
        row.update(vehicle_day=r['day'], arms=arms, s_acted=act,
                   window_id=w['window_id'], s_menu=['b:%d'%i for i in swaps] if act else [], L=L, L_band=band)
        # Absent reference is not a policy abstention. Absent keys are
        # separately marked unavailable by the analysis adapter.
        for key, policy in [('p_del','P_del'),('g_direct','G_direct')]:
            if policy not in ref:
                continue
            source = ref[policy]
            row[key] = None
            if not source['acted'][j]:
                continue
            slot = int(source['slot'][j])
            need(L > 0 and slot in dels)
            deletion = 'a:%d'%dels[slot]
            if key == 'p_del':
                row[key] = dict(action=deletion, menu=['a:%d'%i for i in dels.values()])
            else:
                pos = int(source['feature_row'][j])-offset
                need(0 <= pos < len(swaps))
                i = swaps[pos]
                need(w['actions'][i]['slot'] == slot and
                     w['actions'][i]['candidate'] == source['candidate_index'][j])
                row[key] = dict(action='a:%d'%i, deletion=deletion,
                                same_slot_swaps=['a:%d'%c for c in swaps if w['actions'][c]['slot']==slot])
        rows.append(row)
        offset += len(swaps)
    missing_theta = ([] if 'P_del' in ref else ['theta1','theta2']) + (
        [] if 'G_direct' in ref else ['theta3','theta4'])
    return dict(windows=rows, unavailable=missing, missing_theta=missing_theta,
                missing_references=[k for k in ('P_del','G_direct') if k not in ref])


def prepare(metadata, stages, delta_wf):
    """stages: (seed, ledger_sha, ledger.windows, private, sealed_refs) in WF order."""
    need(metadata['schema'] == 'wf-apply-metadata-proposal-2')
    meta = metadata['rows']
    need(meta and len(set(r['key'] for r in meta)) == len(meta))
    need(tuple(x[0] for x in stages) == day.SYSTEMS)
    need(type(delta_wf) is float and Decimal(str(delta_wf)) == DELTA)
    days, recs = {}, {}
    for r in meta:
        trip = (r['city'], r['vehicle'], r['date'])
        need(r['city'] in day.CITIES and r['day'] and days.setdefault(r['day'], trip) == trip)
        need(recs.setdefault(r['recording'], r['day']) == r['day'])
    seeds = {}
    for seed, pin, windows, a, refs in stages:
        need(len(pin)==64 and bytes.fromhex(pin).hex()==pin)
        seeds[str(seed)] = dict(member(meta, windows, a, refs), ledger=pin)
    return enc(dict(delta_wf=delta_wf, systems=seeds, schema='wf31-day-v2'))


def analyze(sealed, committed_sha, losses):
    """Consume already-derived per-key action ADE in mm from the same join."""
    need(digest(sealed) == committed_sha)
    z = json.loads(sealed)
    need(Decimal(str(z['delta_wf'])) == DELTA)
    need(z['schema']=='wf31-day-v2')
    packages = {s:z['systems'][str(s)] for s in day.SYSTEMS}
    refs = {name:(0.,z['delta_wf']) for name in pa.THETA}
    out = pa.analyze(packages, losses, stat, refs, delta_wf=z['delta_wf'])
    out['tables'] = {name:{str(k):v for k,v in table.items()} for name,table in out['tables'].items()}
    out['theta_references'] = {k:list(v) for k,v in refs.items()}
    out['missing_theta'] = {str(s):p['missing_theta'] for s,p in packages.items()}
    return out
