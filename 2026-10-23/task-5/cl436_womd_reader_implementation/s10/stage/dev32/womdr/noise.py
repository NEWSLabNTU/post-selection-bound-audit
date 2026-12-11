"""Items 9-10 seed side (rows 129-148 inputs) and the CL308 seal consumer (spec Input row 29; Z:23-37,97-106; Y B1).

Consumer of the CL308 per-seed seal exactly as CL308's pinned producer writes it (cl308_common.py / cl308_consumer.py,
pin 4da65dcd; CL436 supplement 01). Supplement 04: CL308 runs in waves; each seed's seal names its wave's pin and
identity map (receipts.load_waves verifies every later wave against wave 1):
  <gates>/SEED_SEAL_<seed>.json          {'passed', 'manifest_sha256', 'identity_map_sha256', ...}; bound by digest
  <gates>/SEED_MANIFEST_<seed>.jsonl      one line per file: method, a, kind ('HEADER.json' | 'INDEX.jsonl' |
                                          'LAUNCHES.jsonl' | 'RUNS.jsonl' | 'shard'), path (relative to <data>), sha256,
                                          bytes, scenario_id (shards)
  <gates>/IDENTITY_MAP.jsonl              scenario_id, w, k, L, slot_ids, cand_ids, superset_index, meta_sha256,
                                          npz_sha256, counts {N1, N1b, N2, order}, ...
  <data>/<seed>/<method>/a<i>/...         HEADER.json (method, a, seed, exp, amplitude, fields, formal_ledger digests,
                                          cache_windows_sha256, ...), INDEX.jsonl rows (scenario_id, w, k, L, n_rows,
                                          sha256, ...) in w order, one NPZ shard per window with n_rows > 0
  shard NPZ                               N1/N1b: traj (n,6,30,2) f32, probs (n,6) f32, top1 (n,) i16; row q = (o, r) with
                                          o = q // L + 1, r = q % L; N2: also a_type, o_slot, i_index (full action list,
                                          native row first)
A passed seal holds all ten partitions (cl308_gpu.py:605); a missing partition or any mismatch stops before access.
Scoring uses the bound kernels (ego_scorer.multimodal_metrics via scoring.draw_row_ades; cl131 score_window for N2).
"""
import io
import json
import math
import os

import numpy as np

from . import draws as DR
from . import scoring as SG
from .common import DELTAS, EPSILONS, NOISE_EXPERIMENT, Stop, check_sha, sha256_bytes
from .inputs import confined

NPZ_FIELDS = {'N1': ('probs', 'top1', 'traj'), 'N1b': ('probs', 'top1', 'traj'),
              'N2': ('a_type', 'i_index', 'o_slot', 'probs', 'top1', 'traj')}
AMPS = {'N1': DELTAS, 'N1b': DELTAS, 'N2': EPSILONS}
META_KINDS = ['HEADER.json', 'INDEX.jsonl', 'LAUNCHES.jsonl', 'RUNS.jsonl']
CL308_PARTS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(len(AMPS[m]))]
ROW_ORDER = ('q ascending', 'formal main-action order (native, deletions, replacements o outermost)')
WINDOW_ORDER = 'lexical UTF-8 byte order of scenario_id (w ascending)'


def re_sha(v):
    import re
    return isinstance(v, str) and re.fullmatch(r'[0-9a-f]{64}', v) is not None


def ref_actions(slot_ids, cand_ids):
    nv = 0
    while nv < len(slot_ids) and slot_ids[nv] is not None:
        nv += 1
    acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, nv)]
    if cand_ids:
        acts += [(2, o, i) for o in range(1, nv) for i in range(len(cand_ids))]
    return acts


def expected_rows(method, k, L):
    return (1 + k + k * L) if method == 'N2' else k * L


class Seal:
    """One seed's sealed CL308 package (supplement 02 finding 8), opened only through its digest-bound seal record.

    Verified completely before any access, on the full superset, against the pinned producer's own writers
    (cl308_cpu.py:181-193 identity map; cl308_forward.py:222-311 header and index; cl308_gpu.py:462-608 launches, runs,
    manifest and seal): all ten partitions; manifest sorted by path bytes with scoped paths
    '<seed>/<method>/a<i>/{HEADER.json,INDEX.jsonl,LAUNCHES.jsonl,RUNS.jsonl,w/<cache npz basename>}'; identity map in
    independent UTF-8 lexical order with w = lexical rank, cache maps, fold, formal shard, counts and null pre-eligibility
    fields; header version/seed/method/exp/a/amplitude/root seed/batch/store/fields/row and window order/cache/formal
    ledger/checkpoint/tools/producer; index rows k/L/n_rows/q/file/sha256/bytes/n_batches/cache digest with the
    zero-row convention, equal to the manifest shard lines (no fallback); launch and run records against the pin; seal
    totals; the 30-set root's index and header digests; every shard's fields, dtypes, shapes, finite values, first-argmax
    Top-1, aligned prefixes and N2 action keys."""

    def __init__(self, spec, seed, cfg, cache, metas, root30=None):
        from .common import fold_of, utf8_key
        from .release import REGISTERED_CHECKPOINTS
        from .receipts import load_waves
        self.seed, s = seed, str(seed)
        want = (spec.get('seal_sha256') or {}).get(s)
        seal_ent = ((cfg.get('noise_gates') or {}).get(s) or {}).get('positive_seal')
        if not want or not seal_ent or seal_ent[1] != want:
            raise Stop('noise_seal', 'no sealed CL308 package bound for this seed')
        sp = seal_ent[0]
        check_sha(sp, want, 'CL308 seed seal')
        with open(sp, encoding='utf-8') as f:
            seal = json.load(f)
        if seal.get('passed') is not True or str(seal.get('seed')) != s:
            raise Stop('noise_seal', 'seed seal not passed or names another seed')
        # supplement 04: the seed's own seal selects its wave's pin, identity map and directories
        waves = load_waves(cfg)
        mine = [w for w in waves if w['pin_sha'] == seal.get('code_pin_sha256') and
                w['imap_sha'] == seal.get('identity_map_sha256') and
                os.path.realpath(w['cfg']['gates_dir']) == os.path.realpath(os.path.dirname(sp))]
        if len(mine) != 1:
            raise Stop('noise_seal', 'the seal names no configured wave (pin, identity map, gates directory)')
        wave = mine[0]
        self.gates, self.data = wave['cfg']['gates_dir'], wave['cfg']['data_dir']
        pin_ent = ((cfg.get('noise_gates') or {}).get(s) or {}).get('code_pin')
        if not pin_ent or pin_ent[1] != wave['pin_sha']:
            raise Stop('noise_seal', 'producer pin not bound or not the seal\'s wave pin')
        pin = wave['pin']
        producer = {'pin_sha256': pin_ent[1], 'producer_files': pin['producer_files'], 'tools_sha256': pin['tools_sha256']}
        mp = os.path.join(self.gates, 'SEED_MANIFEST_%d.jsonl' % seed)
        check_sha(mp, seal.get('manifest_sha256'), 'CL308 seed manifest')
        ip = wave['cfg']['identity_map'][0]
        check_sha(ip, seal.get('identity_map_sha256'), 'CL308 identity map')
        # ------------------------------------------------ identity map: independent lexical rank and cache maps
        lex = sorted(cache.ids, key=utf8_key)
        self.w = {sid: i for i, sid in enumerate(lex)}
        with open(ip, encoding='utf-8') as f:
            im = [json.loads(line) for line in f if line.strip()]
        if [x.get('scenario_id') for x in im] != lex:
            raise Stop('noise_seal', 'identity map is not the lexical roster')
        crow = {r['scenario_id']: r for r in cache.rows}
        led_rows = {r['scenario_id']: r for r in json.load(open(os.path.join(cfg['ledgers'][s]['dir'], 'INDEX.json'),
                                                                encoding='utf-8'))}
        self.imap = {}
        for x in im:
            sid = x['scenario_id']
            m, r = metas[sid], crow[sid]
            k, L = int(m['n_occ']), int(m['L_w'])
            fs = (x.get('formal_shards') or {}).get(s)
            ok = x.get('w') == self.w[sid] and x.get('k') == k and x.get('L') == L and \
                x.get('slot_ids') == list(m['slot_ids']) and x.get('cand_ids') == list(m['cand_ids']) and \
                x.get('superset_index') == int(m['superset_index']) and x.get('fold') == fold_of(sid) and \
                x.get('meta_file') == r['meta_file'] and x.get('meta_sha256') == r['meta_sha256'] and \
                x.get('npz_file') == r['npz_file'] and x.get('npz_sha256') == r['npz_sha256'] and \
                isinstance(fs, dict) and fs.get('file') == led_rows[sid]['file'] and \
                fs.get('sha256') == led_rows[sid]['sha256'] and \
                x.get('counts') == {'N1': k * L, 'N1b': k * L, 'N2': 1 + k + k * L, 'order': k} and \
                'compact_eligible_ordinal' in x and x['compact_eligible_ordinal'] is None and \
                'bootstrap_row' in x and x['bootstrap_row'] is None
            if not ok:
                raise Stop('noise_seal', 'identity map row differs from the cache, ledger or fold')
            self.imap[sid] = x
        self.order = lex
        # ------------------------------------------------ manifest: sorted, scoped, complete
        with open(mp, encoding='utf-8') as f:
            lines = [json.loads(line) for line in f if line.strip()]
        if [l['path'].encode('utf-8') for l in lines] != sorted(l['path'].encode('utf-8') for l in lines) or \
                len({l['path'] for l in lines}) != len(lines):
            raise Stop('noise_seal', 'manifest order or duplicate path')
        if seal.get('files') != len(lines) or seal.get('bytes') != sum(int(l['bytes']) for l in lines):
            raise Stop('noise_seal', 'seal totals differ from the manifest')
        self.by_part = {}
        for l in lines:
            if str(l.get('seed')) != s or (l.get('method'), l.get('a')) not in [(m_, a_) for m_, a_ in CL308_PARTS] or \
                    not isinstance(l.get('bytes'), int) or not re_sha(l.get('sha256')) or \
                    float(l.get('amplitude_m', -1)) != AMPS[l['method']][l['a']]:
                raise Stop('noise_seal', 'manifest line fields')
            self.by_part.setdefault((l['method'], l['a']), []).append(l)
        if sorted(self.by_part) != sorted(CL308_PARTS):
            raise Stop('noise_seal', 'the ten partitions are not all sealed')
        self.root30 = root30
        self.formal = {'HEADER.json': cfg['ledgers'][s]['header_sha256'], 'INDEX.json': cfg['ledgers'][s]['index_sha256'],
                       'ACTION_IDENTITIES.jsonl': cfg['ledgers'][s].get('identities_sha256')}
        self.cws = (cfg.get('noise') or {}).get('cache_windows_sha256')
        self.checkpoint = seal.get('checkpoint')
        if (self.checkpoint or {}).get('sha256') != REGISTERED_CHECKPOINTS[seed]:
            raise Stop('noise_seal', 'seal checkpoint')
        self.pin, self.producer = pin, producer
        self.crow, self.metas = crow, metas
        self.parts = {}
        for method, ai in CL308_PARTS:
            self.parts[(method, ai)] = self._verify_partition(method, ai, seal)

    def _read(self, line):
        path = confined(self.data, line['path'])
        with open(path, 'rb') as f:
            data = f.read()
        if len(data) != int(line['bytes']) or sha256_bytes(data) != line['sha256']:
            raise Stop('noise_seal', 'manifest file digest or size')
        return data

    def _verify_partition(self, method, ai, seal):
        s = str(self.seed)
        lines = self.by_part[(method, ai)]
        base = '%s/%s/a%d/' % (s, method, ai)
        meta = {}
        shards = {}
        for l in lines:
            if l['kind'] in META_KINDS:
                if l['path'] != base + l['kind'] or l['kind'] in meta:
                    raise Stop('noise_seal', 'partition metadata path')
                meta[l['kind']] = l
            elif l['kind'] == 'shard':
                if l.get('scenario_id') in shards:
                    raise Stop('noise_seal', 'duplicate shard')
                shards[l.get('scenario_id')] = l
            else:
                raise Stop('noise_seal', 'manifest kind')
        if sorted(meta) != sorted(META_KINDS):
            raise Stop('noise_seal', 'partition metadata files')
        hdr = json.loads(self._read(meta['HEADER.json']).decode('utf-8'))
        want = {'version': self.pin.get('producer_version'), 'seed': s, 'method': method, 'exp': NOISE_EXPERIMENT[method],
                'a': ai, 'amplitude': AMPS[method][ai], 'root_seed': 20261117, 'batch_size': 128, 'store': 'xy30',
                'fields': list(NPZ_FIELDS[method]), 'row_order': ROW_ORDER[method == 'N2'],
                'cache_windows_sha256': self.cws, 'formal_ledger': self.formal, 'checkpoint': self.checkpoint,
                'tools_sha256': self.pin['tools_sha256'], 'producer': self.producer, 'window_order': WINDOW_ORDER}
        if hdr != want:
            raise Stop('noise_seal', 'partition header differs from the bound producer, inputs or checkpoint')
        idx_b = self._read(meta['INDEX.jsonl'])
        index = [json.loads(x) for x in idx_b.decode('utf-8').splitlines() if x.strip()]
        if [r.get('scenario_id') for r in index] != self.order:
            raise Stop('noise_seal', 'partition index order or coverage')
        launches = [json.loads(x) for x in self._read(meta['LAUNCHES.jsonl']).decode('utf-8').splitlines() if x.strip()]
        runs = [json.loads(x) for x in self._read(meta['RUNS.jsonl']).decode('utf-8').splitlines() if x.strip()]
        if not launches or any((L_.get('pin') or {}).get('producer_files') != self.producer['producer_files'] or
                               (L_.get('pin') or {}).get('pin_sha256') != self.producer['pin_sha256'] for L_ in launches):
            raise Stop('noise_seal', 'launch records differ from the pin')
        if not runs or any((r.get('seed'), r.get('method'), r.get('a'), r.get('amplitude')) !=
                           (s, method, ai, AMPS[method][ai]) for r in runs) or \
                runs[-1].get('launch_record_sha256') != meta['LAUNCHES.jsonl']['sha256']:
            raise Stop('noise_seal', 'run records')
        if self.root30 is not None:
            ent = [x for x in self.root30['sets'] if (int(x['seed']), x['method'], int(x['a'])) == (self.seed, method, ai)]
            if len(ent) != 1 or ent[0]['index_sha256'] != meta['INDEX.jsonl']['sha256'] or \
                    ent[0]['header_sha256'] != meta['HEADER.json']['sha256']:
                raise Stop('noise_seal', 'partition differs from the signed 30-set root')
        rows, st = {}, {'files': 0, 'rows': 0, 'bytes': 0, 'zero_count': 0}
        for r in index:
            sid = r['scenario_id']
            x = self.imap[sid]
            k, L = int(x['k']), int(x['L'])
            n = expected_rows(method, k, L)
            if r.get('w') != self.w[sid] or r.get('k') != k or r.get('L') != L or r.get('n_rows') != n or \
                    r.get('q') != [0, n] or r.get('cache_npz_sha256') != self.crow[sid]['npz_sha256']:
                raise Stop('noise_seal', 'partition index row')
            if n == 0:
                if method == 'N2' or r.get('file', 'x') is not None or r.get('sha256', 'x') is not None or \
                        r.get('bytes') != 0 or sid in shards:
                    raise Stop('noise_seal', 'zero-row convention')
                st['zero_count'] += 1
                rows[sid] = r
                continue
            l = shards.get(sid)
            fname = 'w/' + os.path.basename(self.crow[sid]['npz_file'])
            if l is None or r.get('file') != fname or l['path'] != base + fname or not re_sha(r.get('sha256')) or \
                    l['sha256'] != r['sha256'] or l['bytes'] != r.get('bytes') or \
                    r.get('n_batches') != -(-n // 128) or l.get('w') != r['w'] or l.get('q') != [0, n] or \
                    l.get('rows') != n or l.get('cache_npz_sha256') != r['cache_npz_sha256']:
                raise Stop('noise_seal', 'index and manifest shard records differ')
            self._content(method, sid, self._read(l), n, x)          # full superset content check
            st['files'] += 1
            st['rows'] += n
            st['bytes'] += l['bytes']
            rows[sid] = r
        if set(shards) != {sid for sid, r in rows.items() if r['n_rows'] > 0}:
            raise Stop('noise_seal', 'shard set differs from the index')
        tot_k = {w: int(self.imap[w]['k']) for w in self.order}
        tot_L = {w: int(self.imap[w]['L']) for w in self.order}
        exp_rows = sum(expected_rows(method, tot_k[w], tot_L[w]) for w in self.order)
        if st['rows'] != exp_rows:
            raise Stop('noise_seal', 'partition row total')
        got = {k_: v for k_, v in st.items() if v}
        pc = ((seal.get('partitions') or {}).get('%s|%s|%d' % (s, method, ai)) or {})
        if pc.get('failures') != 0 or pc.get('counts') != got:
            raise Stop('noise_seal', 'seal partition totals differ from the verified partition')
        return {'method': method, 'a': ai, 'rows': rows, 'shards': shards,
                'header_sha256': meta['HEADER.json']['sha256'], 'index_sha256': meta['INDEX.jsonl']['sha256']}

    @staticmethod
    def _content(method, sid, data, n, x):
        with np.load(io.BytesIO(data), allow_pickle=False) as z:
            arr = {k: z[k] for k in z.files}
        if sorted(arr) != sorted(NPZ_FIELDS[method]):
            raise Stop('noise_seal', 'shard fields')
        if arr['traj'].shape != (n, 6, 30, 2) or arr['traj'].dtype != np.float32 or arr['probs'].shape != (n, 6) or \
                arr['probs'].dtype != np.float32 or arr['top1'].dtype != np.int16 or arr['top1'].shape != (n,):
            raise Stop('noise_seal', 'shard dtype or shape')
        if not (np.isfinite(arr['traj']).all() and np.isfinite(arr['probs']).all()):
            raise Stop('noise_seal', 'non-finite shard values')
        if not np.array_equal(arr['top1'], np.argmax(arr['probs'], axis=-1).astype(np.int16)):
            raise Stop('noise_seal', 'stored Top-1 is not the first argmax')
        k, L = int(x['k']), int(x['L'])
        if method == 'N2':
            if arr['a_type'].dtype != np.int8 or arr['o_slot'].dtype != np.int16 or arr['i_index'].dtype != np.int32:
                raise Stop('noise_seal', 'N2 key dtypes')
            keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
            if keys != ref_actions(x['slot_ids'], x['cand_ids']):
                raise Stop('noise_seal', 'N2 action keys')
        elif L >= 32:
            q = np.arange(n)
            pre = (q % L < 32) if method == 'N1' else (q < 448)
            if int(pre.sum()) != 448:
                raise Stop('noise_seal', 'aligned prefix size')
        return arr

    def partition(self, method, ai):
        return self.parts[(method, ai)]

    def load(self, part, sid):
        """Re-read one verified shard inside the read (digest and content checked again)."""
        r = part['rows'][sid]
        n = int(r['n_rows'])
        if n == 0:
            return None
        line = part['shards'][sid]
        return self._content(part['method'], sid, self._read(line), n, self.imap[sid])


class NoiseHook:
    name = 'noise'

    root30 = None

    def prepare(self, seed, cfg, cache, metas):
        if not cfg.get('noise'):
            raise Stop('noise_seal', 'no sealed noise package bound')            # blocks access (finding 4)
        return {'available': True, 'seal': Seal(cfg['noise'], seed, cfg, cache, metas, self.root30)}

    def run(self, ctx):
        seed, final, scenes, truth, ES, SCORING = (ctx[k] for k in ('seed', 'final', 'scenes', 'truth', 'ES', 'SCORING'))
        ex = ctx['extra'][self.name]
        W, D, M = ctx['W'], ctx['D'], ctx['M']
        R = M.shape[0]
        n = len(final)
        status = {'N1': {}, 'N1b': {}, 'N2': {}}
        agg = {'search': {}, 'n2_ledgers': {}}
        if not ex['available']:
            ctx['aggregates']['noise'] = {'input_status': ex['reason']}
            return
        seal = ex['seal']
        H = np.array([scenes[w]['q152']['H_top1'] for w in final])
        Hbar = math.fsum(H.tolist()) / n
        mask = np.ones(30, dtype=bool)
        score_rows = []
        u32 = ctx['aggregates']['items_1_8'].get('alignment_abstain_U32')
        parts = {}
        # ---------------------------------------------------------------- N1 / N1b search
        for method in ('N1', 'N1b'):
            for ai, amp in enumerate(DELTAS):
                part = seal.partition(method, ai)
                parts['%s|%d' % (method, ai)] = {'header_sha256': part['header_sha256'],
                                                 'index_sha256': part['index_sha256']}
                P = np.zeros(n)
                Sg = np.zeros(n)
                Wl = np.zeros(n)
                AL = np.full(n, np.nan)
                for i, w in enumerate(final):
                    sc = scenes[w]
                    L, k = sc['L'], sc['n_occ']
                    z = seal.load(part, w)
                    if z is None:
                        if k * L != 0:
                            raise Stop('noise_seal', 'empty shard for a window with draws')
                        continue
                    q = np.arange(k * L)
                    J = SG.draw_row_ades(ES, z['traj'], z['probs'], truth[w], mask)
                    g = sc['J'][0] - J
                    P[i] = max(0.0, float(g.max()))
                    Sg[i] = math.fsum(g.tolist()) / len(g)
                    Wl[i] = max(0.0, float(-g.min()))
                    if L >= 32:
                        pre = (q % L < 32) if method == 'N1' else (q < 448)
                        if int(pre.sum()) != 448:
                            raise Stop('noise_seal', 'aligned prefix size')
                        AL[i] = max(0.0, float(g[pre].max()))
                    for qq, jj in zip(q, J):
                        score_rows.append((w, method, amp, int(qq), float(jj), float(sc['J'][0] - jj)))
                key = '%s|%g' % (method, amp)
                agg['search'][key] = search_stats(D, R, P, Sg, Wl, AL, H, Hbar, n, u32,
                                                  np.array([scenes[x]['L'] >= 1 for x in final]))
                rd, (sn, cn, sd, cd), psum, hsum = agg['search'][key].pop('_rho_components')
                ck = 'search|%s|rho|seed%d' % (key, seed)
                cr = ctx.setdefault('ratio_components', [])
                if n <= 4:
                    cr.append((ck, 'point', None, n, None, None, n, None, 0, 'suppressed_small_cell'))
                else:
                    pt = agg['search'][key]['rho']['point']
                    cr.append((ck, 'point', psum, n, psum / n, hsum, n, hsum / n, int(pt is not None),
                               '' if pt is not None else 'zero denominator'))
                    for b_ in range(R):
                        ok = bool(np.isfinite(rd[b_]))
                        cr.append((ck, b_, sn[b_], int(cn[b_]), sn[b_] / cn[b_] if cn[b_] else None, sd[b_], int(cd[b_]),
                                   sd[b_] / cd[b_] if cd[b_] else None, int(ok), '' if ok else 'zero denominator'))
                status[method][str(ai)] = 'available'
        # ---------------------------------------------------------------- N2 ledgers (own S0')
        for ei, eps in enumerate(EPSILONS):
            part = seal.partition('N2', ei)
            led = 'eps%d' % ei
            parts['N2|%d' % ei] = {'header_sha256': part['header_sha256'], 'index_sha256': part['index_sha256']}
            acts, wins, Hs, Hd = [], [], [], []
            for w in final:
                sc = scenes[w]
                meta = sc['meta']
                z = seal.load(part, w)
                if z is None or len(z['a_type']) != 1 + sc['n_occ'] + sc['n_occ'] * sc['L']:
                    raise Stop('noise_seal', 'N2 action count')
                if not (np.array_equal(z['a_type'], sc['kind']) and np.array_equal(z['o_slot'], sc['o']) and
                        np.array_equal(z['i_index'], sc['ii'])):
                    raise Stop('noise_seal', 'N2 action keys differ from the original ledger')
                s2 = SG.score_ledger_window(SCORING, ES, z, w, meta['slot_ids'], meta['cand_ids'], truth[w], mask)
                acts.extend(SG.actions_projection(s2, meta['slot_ids'], meta['cand_ids']))
                wr = SG.windows_projection(s2, sc['L'], sc['n_occ'])
                wins.append((w, wr['L_w'], wr['n_occ'], wr['H_w_mm'], wr['J_S0_mm'], wr['max_G_del_mm'], wr['best_swap']))
                Hs.append(wr['H_w_mm'])
                D_ = s2['D']
                dele = s2['kind'] == 1
                Hd.append(max(0.0, float(D_[dele].max())) if (sc['L'] >= 1 and dele.any()) else 0.0)
            W.csv('seed/%d/%s/actions.csv' % (seed, led),
                  ['window_id', 'a_type', 'o_slot', 'o_id', 'i_id', 'i_index', 'J_top1_mm', 'D_mm'], acts, 'KJ')
            W.csv('seed/%d/%s/windows.csv' % (seed, led),
                  ['window_id', 'L_w', 'n_occ', 'H_w_mm', 'J_S0_mm', 'max_G_del_mm', 'best_swap'], wins, 'KJL')
            t1 = SG.t1_targets(Hs, Hd)
            W.csv('seed/%d/%s/T1_B1.csv' % (seed, led), ['item', 'metric', 'stratum', 'stat', 'value'],
                  [('T1', k_, 'all', 'scenario-equal mean', v) for k_, v in sorted(t1.items())], 'G')
            agg['n2_ledgers'][led] = {'epsilon_m': eps, 'H_bar_prime': t1['H (oracle headroom)']}
            status['N2'][str(ei)] = 'available'
        if score_rows:
            W.csv('seed/%d/NOISE_SCORES.csv' % seed, ['window_id', 'method', 'delta_m', 'q', 'J_top1_mm', 'gain_mm'],
                  score_rows, 'KJ')
        agg['input_status'] = status
        agg['partitions'] = parts
        ctx['aggregates']['noise'] = agg


def search_stats(D, R, P, Sg, Wl, AL, H, Hbar, n, u32, repl):
    """Per seed x method x amplitude (rows 129-140): A98 strict bands on draws 0-19999."""
    out = {}
    from .writers import addendum_cell
    for nm, v in (('P_bar', P), ('signed_gain', Sg), ('worst_loss', Wl)):
        dm, _, _ = DR.mean_draws(D, v, R)
        b, bad = DR.strict_band(dm, 'A98')
        out[nm] = addendum_cell({'point': math.fsum(v.tolist()) / n, 'A98': b, 'undefined_draws': bad, 'support': n}, n)
    rd, comps = DR.ratio_of_means_draws(D, P, H, R)
    b, bad = DR.strict_band(rd, 'A98')
    out['rho'] = addendum_cell({'point': (math.fsum(P.tolist()) / n) / Hbar if Hbar != 0 else None, 'A98': b,
                                'undefined_draws': bad, 'denominator_H_bar': Hbar, 'support': n}, n)
    out['_rho_components'] = (rd, comps, math.fsum(P.tolist()), math.fsum(H.tolist()))
    from .wrappers import spearman168
    nr = int(repl.sum())
    out['P_vs_H_spearman_replaceable'] = spearman168(P[repl], H[repl]) if nr > 4 else None
    out['P_vs_H_spearman_support'] = nr
    sup = np.isfinite(AL)
    if sup.any():
        dm, _, _ = DR.mean_draws(D, AL, R)
        b, bad = DR.strict_band(dm, 'A98')
        out['aligned_max'] = addendum_cell({'point': math.fsum(AL[sup].tolist()) / int(sup.sum()), 'A98': b,
                                            'undefined_draws': bad, 'support_L_ge_32': int(sup.sum()),
                                            'item5_abstain_U32': u32}, int(sup.sum()))
    return out
