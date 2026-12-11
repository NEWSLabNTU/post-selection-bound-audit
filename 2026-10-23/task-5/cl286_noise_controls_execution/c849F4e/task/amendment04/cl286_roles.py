"""Production A/B/C roles and both pre-write checks. Only scalar products leave a role."""
import contextlib
import csv
import math
import os
import sys
from pathlib import Path

import cl286_analysis as AN
from cl286_runtime import checked, checked_spec, csv_rows, digest, load, load_module, resolved, save_new


class Roles:
    def __init__(self, cfg, binding):
        self.cfg, self.binding = cfg, binding
        self.paths = cfg['paths']
        self.data = Path(self.paths['data'])
        self.cache = self.paths['cache']
        sys.path.insert(0, self.paths['cl131_root'])
        from cl131 import cache_build, ledger, scoring, semantics
        from cl131 import common
        self.CB, self.L, self.SC, self.common = cache_build, ledger, scoring, common
        for module in (cache_build, ledger, scoring, semantics, common):
            resolved(module, Path(self.paths['cl131_root']) / 'cl131' / (module.__name__.split('.')[-1] + '.py'))
        self.F = load_module('cl286_forward', self.paths['forward'])
        for name, module in list(sys.modules.items()):
            if name == 'cl131' or name.startswith('cl131.'):
                filename = '__init__.py' if name == 'cl131' else name.split('.')[-1] + '.py'
                resolved(module, Path(self.paths['cl131_root']) / 'cl131' / filename)
        self.D = load_module('cl286_bound_description', self.paths['desc'])
        self.X = load_module('cl286_bound_cross', self.paths['cross'])
        self.W = load_module('cl286_bound_wrapper', self.paths['wrap'])
        self.C = load_module('cl286_bound_desc_wrapper', self.paths['desc_wrap'])
        self.SI = self.D.load_stat_inference(self.paths['stat'])
        self.ES = self.SC.load_ego_scorer(self.paths['scorer'])
        resolved(self.ES, Path(self.paths['scorer']) / 'ego_scorer.py')
        resolved(sys.modules['reference_predictors'], Path(self.paths['scorer']) / 'reference_predictors.py')
        self.city = self.D.load_city_map(self.paths['city'], cfg['city_sha256'])
        self.factory = self.SC.H5Truth

    def seed(self, seed):
        return self.binding['seeds'][seed]

    def share(self, seed, epsilon):
        root = getattr(self, 'output_data', self.data)
        return root / 'N2' / seed / str(AN.EPS.index(epsilon))

    def ledger_path(self, seed, epsilon):
        return self.data / 'N2' / seed / str(AN.EPS.index(epsilon)) / 'ledger'

    def open_args(self, seed):
        return (self.cfg['split'], self.paths['h5'], self.cache, 'scoring', load(self.seed(seed)['unlock']))

    def roster(self, seed):
        windows = AN.keyed(csv_rows(self.seed(seed)['windows']), seed)
        if len(windows) != self.cfg['windows'] or sum(int(r['L_w']) > 0 for r in windows.values()) != self.cfg['replaceable']:
            raise ValueError(f'{seed}: invalid registered window counts')
        if any(r['scorable'] != 'True' for r in windows.values()):
            raise ValueError(f'{seed}: unscorable registered window')
        return windows

    def prepare(self):
        for path, sha in self.cfg['gates'].items():
            if load(checked(path, sha)).get('passed') is not True:
                raise ValueError(f'historical gate failed: {path}')
        checked(Path(self.cache) / 'HEADER.json', self.cfg['cache_header_sha256'])
        for item in self.binding['files'].values():
            checked(item['path'], item['sha256'])
        attested = {str(Path(i['path']).resolve()) for i in self.binding['files'].values()}

        def require(path):
            if str(Path(path).resolve()) not in attested:
                raise ValueError(f'missing authenticated input: {path}')

        for seed in AN.SEEDS:
            src = self.seed(seed)
            checked(Path(src['ledger']) / 'HEADER.json', self.cfg['ledger_headers'][seed])
            for field, expected in self.cfg['input_sha256'][seed].items():
                checked(src[field], expected)
            for field in ('actions', 'windows', 't1', 'unlock', 'u32', 'support_windows'):
                require(src[field])
            for field in ('actions', 'windows'):
                spec = src[field + '_spec']
                for path in spec.split('::')[1:-1:2] if spec.startswith('json::') else [spec.split('::')[1]]:
                    require(path)
                checked_spec(self.W, spec, src[field])
            self.common.check_split(self.cfg['split'], 'scoring', load(src['unlock']))
            for idx in ('HEADER.json', 'LEDGER.jsonl'):
                require(Path(src['ledger']) / idx)
        for idx in ('HEADER.json', 'WINDOWS.jsonl'):
            require(Path(self.cache) / idx)
        for key in ('p12', 'p13', 'p23'):
            require(self.binding[key])
            checked(self.binding[key], self.cfg['input_sha256'][key])
        require(self.binding['seal'])
        checked(self.binding['seal'], self.cfg['input_sha256']['seal'])
        self.verify_seal()
        reference = self.roster(AN.SEEDS[0])
        for seed in AN.SEEDS[1:]:
            AN.check_roster(reference, self.roster(seed), seed)
        for key in ('p12', 'p13', 'p23'):
            AN.check_roster(reference, AN.keyed(csv_rows(self.binding[key]), key), key)
        for s in AN.SEEDS:
            for epsilon in AN.EPS:
                share = self.share(s, epsilon)
                for part in ('scoring', 'desc', 'staging', 'out', 'scoring.sha256', 'authorized-out'):
                    if (share / part).exists():
                        raise ValueError(f'output collision {share / part}')

    def permit_structure(self):
        permits = self.binding.get('cross_permitted')
        if not isinstance(permits, dict) or permits.get('authority') not in self.binding['files']:
            raise ValueError('CL168 pre-write permission unresolved: missing authority')
        for key in ('rho_D', 'st', 'ts'):
            bounds = permits.get(key)
            if not isinstance(bounds, list) or len(bounds) != 2 or any(type(n) is not int for n in bounds):
                raise ValueError(f'CL168 {key}: expected two integer bounds')
            if bounds[0] > bounds[1]:
                raise ValueError(f'CL168 {key}: lower bound exceeds upper bound')
        return permits

    def u32_support(self, seed, windows=None):
        src = self.seed(seed)
        support = AN.keyed(csv_rows(src['support_windows']), seed + ' support_windows')
        windows = self.roster(seed) if windows is None else windows
        want = {wid for wid, r in support.items() if int(r['L_w']) >= 32}
        match = [r for r in csv_rows(src['u32']) if (r['item'], r['stratum'], r['stat'], r['metric']) ==
                 ('common support (L_w >= 32): H^(n)', 'n=32', 'day-equal mean', 'Top-1 ADE')]
        if len(match) != 1 or int(match[0]['n_windows']) != len(want):
            raise ValueError(f'{seed}: U32 row or support mismatch')
        if want != {wid for wid, r in windows.items() if int(r['L_w']) >= 32}:
            raise ValueError(f'{seed}: U32 window identities differ')
        if want and AN.number(match[0]['value']) is None:
            raise ValueError(f'{seed}: missing U32 value')
        return want, match[0]

    def late_checks(self):
        self.permit_structure()
        reference = self.roster(AN.SEEDS[0])
        for seed in AN.SEEDS:
            self.u32_support(seed)
            src = self.seed(seed)
            self.W.read_t1b1(src['t1'])
            for field in ('actions', 'windows'):
                checked_spec(self.W, src[field + '_spec'], src[field])
        needed = {'window_id', 'recording_id', 'vehicle_day', 'L_w', 'a_s', 'a_t',
                  'H_s', 'H_t', 'g_st', 'g_ts'}
        for key in ('p12', 'p13', 'p23'):
            rows = AN.keyed(csv_rows(self.binding[key]), key)
            AN.check_roster(reference, rows, key)
            for wid, row in rows.items():
                if not needed <= row.keys():
                    raise ValueError(f'{key}: missing columns {sorted(needed - row.keys())}')
                for side in ('s', 't'):
                    AN.winner(row, side)
                for field in ('g_st', 'g_ts'):
                    AN.number(row[field])
        return {'seeds': list(AN.SEEDS), 'pairs': ['p12', 'p13', 'p23'], 'passed': True}

    def input_identities(self, seed, epsilon):
        src = self.seed(seed)
        paths = [Path(src['ledger']) / n for n in ('HEADER.json', 'LEDGER.jsonl')]
        if epsilon is None:
            paths += [self.data / m / seed / str(ai) / 'INDEX.jsonl'
                      for m in AN.METHODS for ai in range(len(self.F.AMPS[m]))]
        else:
            paths += [self.ledger_path(seed, epsilon) / n for n in ('HEADER.json', 'LEDGER.jsonl')]
        return {str(p): digest(p) for p in paths}

    def verify_seal(self):
        count = size = 0
        seen = set()
        with open(self.binding['seal'], encoding='utf-8') as stream:
            for line in stream:
                if line.startswith('#'):
                    continue
                sha, length, s, method, ai, amp, name = line.split()
                path = self.data / name
                parts = Path(name).parts
                if not path.resolve().is_relative_to(self.data.resolve()) or parts[:3] != (method, s, ai):
                    raise ValueError(f'seal path/role mismatch {name}')
                if name in seen or s not in AN.SEEDS or float(amp) != self.F.AMPS[method][int(ai)]:
                    raise ValueError(f'duplicate or wrong seal role {name}')
                checked(path, sha)
                if path.stat().st_size != int(length):
                    raise ValueError(f'seal byte count {path}')
                seen.add(name)
                count += 1
                size += int(length)
        if (count, size) != tuple(self.cfg['seal_totals']):
            raise ValueError('seal inventory differs')

    def search(self, seed, access, windows):
        formal = self.seed(seed)['ledger']
        formal_rows = self.L._ledger_rows(formal)
        if formal_rows.keys() != windows.keys():
            raise ValueError(f'{seed}: formal/search support')
        indexes, results = {}, {}
        positive = {wid for wid, w in windows.items() if int(w['L_w']) > 0}
        order = sorted(windows, key=AN.utf8)
        self.raw_gains = {'windows': [wid for wid in order if wid in positive], 'shares': {}}
        for method in AN.METHODS:
            for ai, amp in enumerate(self.F.AMPS[method]):
                directory = self.data / method / seed / str(ai)
                rows = AN.keyed(self.common.read_jsonl(directory / 'INDEX.jsonl'), str(directory))
                if rows.keys() != positive:
                    raise ValueError(f'{directory}: wrong search index support')
                indexes[method, ai] = directory, rows
                results[method, ai] = []
                self.raw_gains['shares'][method, ai] = {'chunks': [], 'offsets': [0], 'amplitude': amp}
        access.acquire(*self.open_args(seed))
        for wi, wid in enumerate(order):
            w = windows[wid]
            Lw, k = int(w['L_w']), int(w['n_occ'])
            if Lw:
                arr, side = self.L.load_shard(formal, formal_rows[wid])
                if side['window_id'] != wid:
                    raise ValueError(f'{wid}: wrong formal shard')
                gt, mask = access.get(wid)
            for (method, ai), (directory, idx) in indexes.items():
                gains = []
                if Lw:
                    noise, side = self.F.read_noise_shard(directory, idx[wid])
                    if (side['window_id'], str(side['seed']), side['method'], side['a'], side['w'], side['k'], side['L_w']) != (wid, seed, method, ai, wi, k, Lw):
                        raise ValueError(f'{wid}: wrong noise shard {directory}')
                    score = AN.score_draws(self.ES, arr, noise, gt, mask)
                    if score is None or abs(score[0] - float(w['J_S0_mm'])) > 1e-6:
                        raise ValueError(f'{wid}: formal baseline mismatch')
                    gains = score[1]
                    raw = self.raw_gains['shares'][method, ai]
                    raw['chunks'].append(gains)
                    raw['offsets'].append(raw['offsets'][-1] + len(gains))
                reduced = AN.reduce_draws(gains, method, k, Lw)
                results[method, ai].append(dict(reduced, window_id=wid, vehicle_day=w['vehicle_day'],
                                                recording_id=w['recording_id'], L_w=Lw, H=float(w['H_w_mm'])))
        return results

    def score(self, seed, epsilon, access):
        base = self.share(seed, epsilon)
        self.SC.score_ledger(str(self.ledger_path(seed, epsilon)), self.cache, access.acquire(*self.open_args(seed)),
                             self.paths['scorer'], str(base / 'scoring'))
        files = [base / 'scoring' / n for n in ('actions.csv', 'windows.csv', 'SUMMARY.json')]
        save_new(base / 'scoring.sha256', ''.join(f'{digest(p)}  {p}\n' for p in files))

    def verify_scores(self, base):
        for name in ('actions.csv', 'windows.csv', 'SUMMARY.json'):
            path = base / 'scoring' / name
            checked_spec(self.W, f'list::{base / "scoring.sha256"}::{path}', path)

    def description_guard(self, base, ledger=None):
        self.verify_scores(base)
        actions = self.D.iter_action_groups(str(base / 'scoring/actions.csv'))
        bound = switched = 0
        for wid, arrays, side, meta, feats, _ in self.D.iter_ledger_windows(str(ledger or base / 'ledger'), self.cache):
            awid, group = next(actions, (None, None))
            if awid != wid or len(group) != len(arrays['a_type']):
                raise ValueError(f'{wid}: invalid action group')
            structure = self.D.structure(side, meta, feats)
            swaps = []
            boundary_matches = 0
            for j, row in enumerate(group):
                typ, slot, ci = (int(arrays[k][j]) for k in ('a_type', 'o_slot', 'i_index'))
                candidate = side['cand_ids'][ci] if ci >= 0 else ''
                if (int(row['a_type']), int(row['o_slot']), row['i_id']) != (typ, slot, candidate):
                    raise ValueError(f'{wid}: invalid CL152 action identity')
                if typ == 2:
                    gain = float(row['D_mm'])
                    if not math.isfinite(gain):
                        raise ValueError(f'{wid}: invalid gain')
                    if ci == structure['b_i'] and slot == structure['b_o']:
                        boundary_matches += 1
                    swaps.append((-gain, slot, ci, row))
            if boundary_matches != int(structure['b_i'] is not None):
                raise ValueError(f'{wid}: ambiguous CL152 boundary action')
            bound += boundary_matches
            if swaps:
                neg, _, _, best = min(swaps, key=lambda x: x[:3])
                if neg < 0 and best['mode_switch'] == 'True':
                    switched += 1
        if next(actions, None) is not None or min(bound, switched) <= 4:
            raise ValueError(f'CL152 pre-write stop: boundary={bound}, switching={switched}')
        return {'boundary': bound, 'switching': switched}

    def describe(self, seed, epsilon, access):
        base = self.share(seed, epsilon)
        ledger = self.ledger_path(seed, epsilon)
        self.description_guard(base, ledger)
        args = ['--cl152', self.paths['desc'], '--windows', str(base / 'scoring/windows.csv'),
                '--actions', str(base / 'scoring/actions.csv'), '--summary', str(base / 'scoring/SUMMARY.json'),
                '--ledger', str(ledger), '--cache', self.cache, '--city-csv', self.paths['city'],
                '--list783', self.paths['list783'], '--stat-inference', self.paths['stat']]
        if self.C.main(['preflight'] + args):
            raise ValueError('CL152 preflight failed')
        factory = self.SC.H5Truth
        self.SC.H5Truth = access.acquire
        try:
            rc = self.C.main(['run'] + args + ['--h5', self.paths['h5'], '--scorer-dir', self.paths['scorer'],
                              '--dev-unlock-json', self.seed(seed)['unlock'], '--out', str(base / 'desc')])
        finally:
            self.SC.H5Truth = factory
        if rc:
            raise ValueError(f'CL152 return {rc}')

    def cross_guard(self, src, base):
        X = self.X
        ws = X.read_windows(src['windows'])
        wt = X.read_windows(str(base / 'scoring/windows.csv'))
        rows, _ = X.process(src['actions'], str(base / 'scoring/actions.csv'), ws, wt)
        counts = {'rho_D': sum(r['L_w'] >= 1 and r['rho_D'] is not None for r in rows),
                  'st': sum(r['a_s'] is not None for r in rows), 'ts': sum(r['a_t'] is not None for r in rows)}
        # The original specification leaves CL168 writability with the authorized decision.
        # Bind the permitted support ranges and their provenance in the truth-stage inputs.
        permits = self.permit_structure()
        for field, n in counts.items():
            bounds = permits.get(field)
            if not bounds or not bounds[0] <= n <= bounds[1]:
                raise ValueError(f'CL168 pre-write stop: {field} count {n}')
        return counts

    def cross(self, seed, epsilon):
        base, src = self.share(seed, epsilon), self.seed(seed)
        self.verify_scores(base)
        self.cross_guard(src, base)
        idx = AN.EPS.index(epsilon)
        # The wrapper promotes within a private directory first; publish its complete verified set atomically.
        draft = base / 'authorized-out'
        args = {'cl168': self.paths['cross'], 'seed-a': seed, 'seed-b': f'{seed}-eps{idx}', 'm-mm': '3.2495481599264366',
                'cl152': self.paths['cross_desc'], 'stat-inference': self.paths['cross_stat'], 'city-csv': self.paths['cross_city'],
                'scorer-dir': self.paths['cross_scorer'], 'staging': str(base / 'staging'), 'out': str(draft),
                't1b1-a': src['t1'], 't1b1-b': str(base / 'desc/T1_B1.csv')}
        for what in ('actions', 'windows'):
            path = base / 'scoring' / (what + '.csv')
            args.update({what + '-a': src[what], what + '-b': str(path), 'expect-' + what + '-a': src[what + '_spec'],
                         'expect-' + what + '-b': f'list::{base / "scoring.sha256"}::{path}'})
        argv = [word for name, val in args.items() for word in ('--' + name, val)]
        # CL168 uses its own bound scorer directory in this process.
        rp = Path(self.paths['cross_scorer']) / 'reference_predictors.py'
        old_reference = sys.modules['reference_predictors']
        load_module('reference_predictors', rp)
        try:
            rc = self.W.main(argv)
        finally:
            sys.modules['reference_predictors'] = old_reference
        if rc:
            hp = self.W.read_t1b1(args['t1b1-b'])[0]['H']
            reason = 'observed H′=0; R and dependent S/S′ NA; monotonicity unavailable' if hp == 0 else 'reconciliation/identity failed'
            raise ValueError(f'CL168 return {rc}: {reason}. Staging unofficial.')
        values = load(draft / 'WRAPPER_VALUES.json')
        if not values['m_consistency']['equal'] or values['original_rc'] != 0 or not load(draft / 'RUN_CHECKS.json')['reconcile']['ok']:
            raise ValueError('unreconciled CL168 staging')
        os.rename(draft, base / 'out')
