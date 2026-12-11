"""One CL807 parent and the per-share child used by the rehearsal and release design."""

import argparse
from collections import Counter
from contextlib import contextmanager
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from cl807_artifacts import Share, disk_guard, prediction_manifest, require_remote_root, share_identity
from cl807_forward import Draws, METHODS, Prepared, VERSIONS, window_ordinals
from cl807_frozen import AMPS
from cl807_gates import (check_mapping, compare_group, constructed_score, need, original_input,
                         positive_input, prefix_gate, pseudo_reference, recorded_counts, tagged_roundtrip,
                         verify_independence, zero_input)
from cl807_shard_records import (assigned, check_directory, clear_stale, commit_record, load_record, make_record,
                                 merge_scope, record_name, scope_list)
from wfledger.history import load_cache_index, load_window
from wfledger.ledger import Ledger, code_sha256
from wfledger.storage import canonical, digest, file_sha, json_new, json_read, json_rows_new, json_verified


PLAN = Path(__file__).resolve().parents[2]
SEED = 20261007
BINDINGS_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
RATE_SHA = 'b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c'
DISPATCH_SHA = '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0'
GATES_DISPATCH_SHA = '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'
VOLUME_SHA = '3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3'
CPU = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
GPU = ('R', 'V')
ACCESS_GATES = ('B10', 'RANK')


def event(name, info):
    print(name, json.dumps(info, sort_keys=True), flush=True)


def share_plan(scope):
    if scope == 'rehearsal':
        return [(m, 1 if m == 'N2' else 0, v) for m in METHODS for v in VERSIONS]
    if scope == 'production':
        return [(m, a, v) for m in METHODS for a in range(len(AMPS[m])) for v in VERSIONS]
    raise ValueError('unknown wave scope')


def admit(receipts, binding, wids_sha, scope, declared_shares):
    need(declared_shares == share_plan(scope), 'each registered amplitude requires separate R and S shares')
    need(set(receipts) == set(CPU + GPU), 'missing or extra positive-forward gate receipt')
    for name, receipt in receipts.items():
        need((receipt['gate'], receipt['status'], receipt['binding'], receipt['window_set_sha256'], receipt['scope'])
             == (name, 'pass', binding, wids_sha, scope), f'gate receipt differs or is scoped incorrectly: {name}')


def name_share(share):
    m, i, v = share
    return f'{m}_a{i}_{v}'


def local_path(name):
    path = (PLAN / name).resolve()
    if PLAN not in path.parents:
        raise ValueError('manifest member resolves outside the bundle')
    return path


def verified_bundle(manifest_path, expected):
    if file_sha(manifest_path) != expected:
        raise ValueError('code bundle manifest SHA differs')
    for row in manifest_path.read_text(encoding='utf-8').splitlines():
        want, name = row.split('  ', 1)
        if file_sha(local_path(name)) != want:
            raise ValueError(f'bound task code or data bytes differ: {name}')


class Run:
    def __init__(self, args):
        self.args = args
        self.root = require_remote_root(args.work)
        self.manifest = json_verified(self.root / 'WAVE.json', args.wave_sha)
        doc = self.manifest
        need(doc['seed'] == SEED and doc['scope'] == 'rehearsal',
             'this seed-bound gate revision accepts only the 20261007 WAVE; production needs its own release identity')
        need((doc['dispatch_sha256'], doc['volume_sha256'], doc['gates_dispatch_sha256'])
             == (DISPATCH_SHA, VOLUME_SHA, GATES_DISPATCH_SHA), 'release bytes differ')
        verified_bundle(self.root / 'BUNDLE_SHA256.txt', doc['code_manifest_sha256'])
        need(file_sha(PLAN / 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json') == BINDINGS_SHA,
             'model binding file changed')
        formal = doc['formal']
        self.cache_path, self.cache_sha = Path(doc['cache']['path']), doc['cache']['sha256']
        self.cache = load_cache_index(self.cache_path, self.cache_sha)
        self.wids = window_ordinals(self.cache['windows'])
        need(len(self.wids) == 2915, 'registered full window count differs')
        self.rows = {row['window_id']: row for row in self.cache['windows']}
        self.ledger = Ledger(formal['path'], formal['sha256'])
        self.meta = {row['window_id']: row for row in self.ledger.windows}
        need(self.meta.keys() == self.rows.keys(), 'formal ledger window set differs from history cache')
        need((self.ledger.header['model']['checkpoint_sha256'], self.ledger.header['model']['epoch'],
              self.ledger.header['store'], self.ledger.header['batch_size'], self.ledger.header['code_sha256'],
              self.ledger.header['cache_sha256'])
             == (doc['checkpoint']['sha256'], 150, 'full', 128, code_sha256(), self.cache_sha),
             'the actual formal model, packing, code or cache identity differs')
        self.selected = list(doc['windows'])
        need(len(set(self.selected)) == len(self.selected) and set(self.selected) <= self.rows.keys(),
             'rehearsal named windows differ')
        self.all_sha = digest(canonical(list(self.wids)))
        self.rehearsal_sha = digest(canonical(self.selected))
        self.binding = dict(seed=SEED, checkpoint_sha256=doc['checkpoint']['sha256'],
                            formal_sha256=formal['sha256'], cache_sha256=self.cache_sha,
                            code_sha256=doc['code_manifest_sha256'], input_window_set_sha256=self.all_sha)
        self.records = self.root / 'records'
        self.records.mkdir(exist_ok=True)

    def window(self, wid):
        return load_window(self.cache_path, self.rows[wid])

    def gate(self, name, info, scope='production'):
        ws = self.all_sha if scope == 'production' else self.rehearsal_sha
        data = dict(gate=name, status='pass', binding=self.binding, window_set_sha256=ws, scope=scope, evidence=info)
        json_new(self.records / f'{scope}_{name}.json', data)

    def positive_receipts(self, scope):
        return {name: json_read(self.records / f'{scope}_{name}.json') for name in CPU + GPU
                if (self.records / f'{scope}_{name}.json').is_file()}

    def steps(self, scope):
        return self.wids if scope == 'production' else self.selected

    def cpu(self, fixture_window):
        from cl807_gpu_admission import CPUFloor

        floor = CPUFloor(self.root)
        wmap, counts = recorded_counts(
            local_path(self.manifest['rates_path']), RATE_SHA)
        check_mapping(self.wids, wmap)
        reference = verify_independence()
        prefix = prefix_gate()
        constructed = constructed_score(fixture_window, self.records / 'constructed_scorer')
        for scope in ('rehearsal', 'production'):
            started = time.monotonic()
            zero, positive, markers = Counter(), Counter(), Counter()
            groups, pseudo, windows = 0, 0, 0
            ws = self.all_sha if scope == 'production' else self.rehearsal_sha
            for wid in self.steps(scope):
                disk_guard(self.root)
                window, ordinal, meta = self.window(wid), self.wids[wid], self.meta[wid]
                original_input(window, meta)
                for method in METHODS:
                    zero.update(zero_input(window, method, ordinal))
                    for a in range(len(AMPS[method])):
                        floor.check()
                        one = positive_input(window, method, a, ordinal)
                        compare_group(one, counts[(wid, method, a)])
                        positive.update(one)
                        groups += 1
                        draw = Draws(window, method, a, ordinal)
                        with tempfile.TemporaryDirectory(prefix='k_', dir=self.root) as test:
                            for version in VERSIONS:
                                header = share_identity(self.binding, method, a, version, scope='gate', windows_sha=ws)
                                markers.update(tagged_roundtrip(draw, header, Path(test) / version))
                pseudo += pseudo_reference(self.ledger, meta)
                original_input(window, meta)
                windows += 1
                event('CL807_CPU_WINDOW', dict(scope=scope, position=windows, window_id=wid,
                      seconds=round(time.monotonic()-started, 2), groups=groups))
            self.gate('P', dict(zero), scope)
            self.gate('T', dict(positive, independent_reference_sha256=reference, S0_before_and_after=2*windows), scope)
            self.gate('U', dict(positive, independent_reference_sha256=reference), scope)
            self.gate('K', dict(markers, windows=windows), scope)
            self.gate('PREFIX', prefix, scope)
            self.gate('PSEUDO', dict(windows=windows, inputs=pseudo), scope)
            self.gate('CONSTRUCTED_LOCAL', constructed, scope)
            self.gate('ZERO_RS', dict(zero), scope)
            self.gate('RECON', dict(groups=groups, windows=windows, table_sha256=RATE_SHA, exact=True), scope)
        floor.check()
        json_new(self.records / 'cpu_training_measured.json', dict(samples=floor.samples, maximum_ratio=floor.maximum))

    def record_identity(self):
        return dict(binding_sha256=digest(canonical(self.binding)), wave_sha256=self.args.wave_sha,
                    rate_sha256=RATE_SHA, gates_dispatch_sha256=GATES_DISPATCH_SHA)

    def window_evidence(self, wid, ws, floor, counts):
        # The statements of run_cl807_r2.py:145-162 for one window, with per-window counters.
        zero, positive, markers = Counter(), Counter(), Counter()
        groups, pseudo = 0, 0
        disk_guard(self.root)
        window, ordinal, meta = self.window(wid), self.wids[wid], self.meta[wid]
        original_input(window, meta)
        for method in METHODS:
            zero.update(zero_input(window, method, ordinal))
            for a in range(len(AMPS[method])):
                floor.check()
                one = positive_input(window, method, a, ordinal)
                compare_group(one, counts[(wid, method, a)])
                positive.update(one)
                groups += 1
                draw = Draws(window, method, a, ordinal)
                with tempfile.TemporaryDirectory(prefix='k_', dir=self.root) as test:
                    for version in VERSIONS:
                        header = share_identity(self.binding, method, a, version, scope='gate', windows_sha=ws)
                        markers.update(tagged_roundtrip(draw, header, Path(test) / version))
        pseudo += pseudo_reference(self.ledger, meta)
        original_input(window, meta)
        return zero, positive, markers, groups, pseudo, ordinal

    def cpu_shard(self, shard, shards, scopes):
        from cl807_gpu_admission import CPUFloor

        windows_dir = self.root / 'cpu_windows'
        windows_dir.mkdir(exist_ok=True)
        base = self.root / 'cpu_shards'
        base.mkdir(exist_ok=True)
        done_path = base / f'DONE_{scopes}_k{shard}_of_{shards}.json'
        need(not done_path.exists(), f'shard already completed: {done_path}')
        work = base / f'{scopes}_k{shard}_of_{shards}' / f'attempt_{os.getpid()}_{time.time_ns()}'
        (work / 'records').mkdir(parents=True)
        floor = CPUFloor(work)
        _, counts = recorded_counts(local_path(self.manifest['rates_path']), RATE_SHA)
        identity = self.record_identity()
        totals = {}
        for scope in scope_list(scopes):
            started = time.monotonic()
            ws = self.all_sha if scope == 'production' else self.rehearsal_sha
            computed, resumed = 0, 0
            for position, wid in assigned(self.steps(scope), shard, shards):
                clear_stale(windows_dir, scope, wid)
                path = windows_dir / record_name(scope, wid)
                if path.exists():
                    load_record(path, identity, scope, wid, position, self.wids[wid])
                    resumed += 1
                    continue
                zero, positive, markers, groups, pseudo, ordinal = self.window_evidence(wid, ws, floor, counts)
                commit_record(windows_dir, make_record(identity, scope, position, wid, ordinal,
                                                       zero, positive, markers, groups, pseudo))
                computed += 1
                event('CL807_CPU_SHARD_WINDOW', dict(scope=scope, shard=shard, shards=shards, position=position,
                      window_id=wid, computed=computed, resumed=resumed, seconds=round(time.monotonic()-started, 2)))
            totals[scope] = dict(computed=computed, resumed=resumed, windows=computed+resumed)
        floor.check()
        json_new(done_path, dict(identity=identity, scopes=scopes, shard=shard, shards=shards, windows=totals,
                                 samples=floor.samples, maximum_ratio=floor.maximum, attempt=str(work)))
        event('CL807_CPU_SHARD_DONE', dict(scopes=scopes, shard=shard, shards=shards, windows=totals))

    def cpu_merge(self, fixture_window, shards, scopes):
        from cl807_gpu_admission import CPUFloor

        windows_dir = self.root / 'cpu_windows'
        identity = self.record_identity()
        summaries = []
        for k in range(shards):
            summary = json_read(self.root / 'cpu_shards' / f'DONE_{scopes}_k{k}_of_{shards}.json')
            need((summary['identity'], summary['scopes'], summary['shard'], summary['shards'])
                 == (identity, scopes, k, shards), f'shard completion record differs: {k}')
            summaries.append(summary)
        steps = {scope: self.steps(scope) for scope in scope_list(scopes)}
        check_directory(windows_dir, steps)
        for scope, rows in steps.items():
            need(sum(s['windows'][scope]['windows'] for s in summaries) == len(rows),
                 f'shard completion counts differ from the registered {scope} windows')
        floor = CPUFloor(self.root)
        wmap, counts = recorded_counts(
            local_path(self.manifest['rates_path']), RATE_SHA)
        check_mapping(self.wids, wmap)
        reference = verify_independence()
        prefix = prefix_gate()
        constructed = constructed_score(fixture_window, self.records / 'constructed_scorer')
        for scope in scope_list(scopes):
            zero, positive, markers, groups, pseudo, windows = merge_scope(
                windows_dir, identity, scope, steps[scope], self.wids)
            self.gate('P', dict(zero), scope)
            self.gate('T', dict(positive, independent_reference_sha256=reference, S0_before_and_after=2*windows), scope)
            self.gate('U', dict(positive, independent_reference_sha256=reference), scope)
            self.gate('K', dict(markers, windows=windows), scope)
            self.gate('PREFIX', prefix, scope)
            self.gate('PSEUDO', dict(windows=windows, inputs=pseudo), scope)
            self.gate('CONSTRUCTED_LOCAL', constructed, scope)
            self.gate('ZERO_RS', dict(zero), scope)
            self.gate('RECON', dict(groups=groups, windows=windows, table_sha256=RATE_SHA, exact=True), scope)
            event('CL807_CPU_MERGE_SCOPE', dict(scope=scope, windows=windows, groups=groups))
        floor.check()
        json_new(self.records / 'cpu_training_measured.json',
                 dict(samples=floor.samples + sum(s['samples'] for s in summaries),
                      maximum_ratio=max([floor.maximum] + [s['maximum_ratio'] for s in summaries])))

    @contextmanager
    def gpu_context(self, purpose):
        from cl807_gpu_admission import guarded
        from model import production_adapter

        source = local_path('cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json')
        with guarded(purpose, self.root) as monitor:
            adapter, identity = production_adapter(json_verified(source, BINDINGS_SHA), SEED, 'cuda:0')
            need(adapter.identity == self.ledger.header['model'], 'actual loaded model differs from the formal header')
            need(identity['checkpoint']['sha256'] == self.binding['checkpoint_sha256'], 'actual checkpoint differs')
            yield adapter, monitor.measure

    def scope_children(self, phase):
        command = [sys.executable, '-B', str(Path(__file__)), str(self.root), self.args.wave_sha, phase]
        for scope in ('rehearsal', 'production'):
            subprocess.run(command + [scope], check=True)

    def zero_scope(self, scope):
        from cl807_gpu import r_window, v_window

        cpu = {name: json_read(self.records / f'{scope}_{name}.json') for name in CPU}
        ws = self.rehearsal_sha if scope == 'rehearsal' else self.all_sha
        for name, receipt in cpu.items():
            need((receipt['status'], receipt['scope'], receipt['binding'], receipt['window_set_sha256'])
                 == ('pass', scope, self.binding, ws), f'CPU gate differs for {name}')
        counts = Counter()
        rfields = share_identity(self.binding, 'N1', 0, 'R', scope='gate', windows_sha=ws, zero=True)
        vfields = share_identity(self.binding, 'N2', 0, 'R', scope='gate', windows_sha=ws, zero=True)
        started = time.monotonic()
        with self.gpu_context('zero_' + scope) as (adapter, measured):
            forward = measured(adapter)
            rfile = self.records / f'{scope}_R_windows.jsonl'
            vfile = self.records / f'{scope}_V_windows.jsonl'
            scratch = self.root / f'{scope}_zero_v'
            with json_rows_new(rfile) as r_evidence, json_rows_new(vfile) as v_evidence:
                for wid in self.steps(scope):
                    disk_guard(self.root)
                    window, meta, ordinal = self.window(wid), self.meta[wid], self.wids[wid]
                    formal = self.ledger.read_predictions(meta)
                    if window.candidate_ids:
                        r = r_window(window, meta, formal, ordinal, forward, rfields)
                        r_evidence(dict(window_id=wid, **r))
                        counts['R_rows'] += r['rows']
                        counts['R_batches'] += r['batches']
                        counts['R_max_abs_xy_m'] = max(counts['R_max_abs_xy_m'], r['max_abs_xy_m'])
                        counts['R_max_abs_probability'] = max(counts['R_max_abs_probability'], r['max_abs_probability'])
                        counts['R_top1_changes'] += r['top1_changes']
                    counts['V_rows'] += v_window(window, meta, formal, ordinal, forward, vfields, scratch, v_evidence)
                    counts['windows'] += 1
                    event('CL807_ZERO_WINDOW', dict(scope=scope, window_id=wid, **counts,
                                                   seconds=round(time.monotonic()-started, 2)))
        self.gate('R', dict(counts, raw_sha256=file_sha(rfile), common_forward='cl807_forward.invoke',
                           storage_roundtrip='cl807_artifacts.encode_predictions/decode_predictions'), scope)
        self.gate('V', dict(counts, raw_sha256=file_sha(vfile)), scope)

    def zero_gate(self):
        self.scope_children("zero-scope")

    def planned(self, root, declared):
        for ident in declared:
            method, a, version = ident
            header = share_identity(self.binding, method, a, version, scope='rehearsal', windows_sha=self.rehearsal_sha)
            child = root / name_share(ident)
            need(child.is_dir(), f'missing required version share: {ident}')
            share = Share(child, header)
            keys = [wid for wid in self.selected if method == 'N2' or self.meta[wid]['candidate_ids']]
            yield share, keys

    def manifest_worker(self):
        out = self.root / 'data_rehearsal'
        doc = prediction_manifest(out, list(self.planned(out, share_plan('rehearsal'))))
        path = self.records / 'REHEARSAL_PREDICTION_MANIFEST.json'
        disk_guard(path.parent, len(canonical(doc)) + 1)
        json_new(path, doc)
        event('CL807_MANIFEST', dict(scope='rehearsal', files=len(doc), sha256=file_sha(path)))

    def share_worker(self, ident):
        declared = share_plan('rehearsal')
        need(ident in declared, 'worker input is not inside rehearsal release')
        # Independent child rechecks the same bound gate bytes, not only the parent arguments.
        admit(self.positive_receipts('rehearsal'), self.binding, self.rehearsal_sha, 'rehearsal', declared)
        admit(self.positive_receipts('production'), self.binding, self.all_sha, 'production', share_plan('production'))
        phase = name_share(ident)
        method, a, version = ident
        dest = self.root / 'data_rehearsal' / phase
        header = share_identity(self.binding, method, a, version, scope='rehearsal', windows_sha=self.rehearsal_sha)
        share = Share(dest, header)
        windows, rows, resumed = [], 0, 0
        started = time.monotonic()
        with self.gpu_context(phase) as (adapter, measured):
            forward = measured(adapter)
            for wid in self.selected:
                disk_guard(self.root)
                result, was_saved = share.produce(Prepared(Draws(self.window(wid), method, a, self.wids[wid])), forward)
                if result is not None:
                    windows.append(wid)
                    rows += len(result['meta']['keys'])
                    resumed += int(was_saved)
        files = share.finish(windows)
        elapsed = time.monotonic() - started
        event('CL807_SHARE', dict(share=phase, windows=len(windows), rows=rows, resumed_windows=resumed,
              bytes=sum((dest/f).stat().st_size for f in files), seconds=elapsed, actions_per_second=rows/elapsed))

    def parent(self):
        receipts = self.positive_receipts('rehearsal')
        planned = share_plan('rehearsal')
        admit(receipts, self.binding, self.rehearsal_sha, 'rehearsal', planned)
        admit(self.positive_receipts('production'), self.binding, self.all_sha, 'production', share_plan('production'))
        for kind, wrong, shares in (
            ('receipt_missing', {k: v for k, v in receipts.items() if k != 'P'}, planned),
            ('version_missing', receipts, [x for x in planned if x != ('N2', 1, 'S')]),
        ):
            try:
                admit(wrong, self.binding, self.rehearsal_sha, 'rehearsal', shares)
            except ValueError as error:
                event('CL807_EXPECTED_REFUSAL', dict(witness=kind, reason=str(error)))
            else:
                raise ValueError(f'parent accepted a missing {kind}')
        disk_guard(self.root)
        (self.root / 'data_rehearsal').mkdir(exist_ok=True)
        base = [sys.executable, '-B', str(Path(__file__)), str(self.root), self.args.wave_sha]
        for method, a, version in planned:
            subprocess.run(base + ['share', method, str(a), version], check=True)
        # Resume a committed version through the identical child CLI, without forwarding its committed windows.
        method, a, version = planned[0]
        subprocess.run(base + ['share', method, str(a), version], check=True)
        subprocess.run(base + ['manifest'], check=True)

    def access_scope(self, scope):
        from cl807_gpu import b10_checkpoint, full_rank
        spec = json_verified(self.root / 'B10_ORDERS.json', self.manifest['b10_orders_sha256'])

        rows = spec[scope]
        checkpoint = self.manifest['checkpoint']
        with self.gpu_context('b10_' + scope) as (adapter, measured):
            result = b10_checkpoint({wid: self.window(wid) for wid in rows['actions']},
                rows['actions'], rows['orders'], adapter, measured, checkpoint['path'], checkpoint['sha256'],
                self.records / f'{scope}_b10_detail.json')
        self.gate('B10', dict(informative=result['informative'], order_sha256=self.manifest['b10_orders_sha256'],
                              raw_sha256=file_sha(self.records / f'{scope}_b10_detail.json')), scope)
        types = Counter()
        for wid in self.steps(scope):
            disk_guard(self.root)
            types.update(full_rank(self.window(wid), self.meta[wid]))
        self.gate('RANK', dict(types), scope)

    def access_gates(self):
        self.scope_children("access-scope")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('work', type=Path)
    parser.add_argument('wave_sha')
    sub = parser.add_subparsers(dest='op', required=True)
    for phase in ('cpu', 'zero', 'rehearsal', 'manifest', 'access'):
        sub.add_parser(phase)
    for phase in ('zero-scope', 'access-scope'):
        scoped = sub.add_parser(phase)
        scoped.add_argument('scope', choices=('rehearsal', 'production'))
    shard_parser = sub.add_parser('cpu-shard')
    shard_parser.add_argument('shard', type=int)
    shard_parser.add_argument('shards', type=int)
    shard_parser.add_argument('--scopes', choices=('rehearsal', 'production', 'both'), default='both')
    merge_parser = sub.add_parser('cpu-merge')
    merge_parser.add_argument('shards', type=int)
    merge_parser.add_argument('--scopes', choices=('rehearsal', 'production', 'both'), default='both')
    child = sub.add_parser('share')
    child.add_argument('method')
    child.add_argument('amplitude_index', type=int)
    child.add_argument('version')
    args = parser.parse_args()
    run = Run(args)
    event('CL807_BEGIN', dict(phase=args.op, wave_sha256=args.wave_sha, seed=SEED))
    if args.op == 'cpu':
        from cl807_fixtures import fixture_window
        run.cpu(fixture_window())
    elif args.op == 'cpu-shard':
        run.cpu_shard(args.shard, args.shards, args.scopes)
    elif args.op == 'cpu-merge':
        from cl807_fixtures import fixture_window
        run.cpu_merge(fixture_window(), args.shards, args.scopes)
    elif args.op == 'zero':
        run.zero_gate()
    elif args.op == 'zero-scope':
        run.zero_scope(args.scope)
    elif args.op == 'access-scope':
        run.access_scope(args.scope)
    elif args.op == 'rehearsal':
        run.parent()
    elif args.op == 'manifest':
        run.manifest_worker()
    elif args.op == 'share':
        run.share_worker((args.method, args.amplitude_index, args.version))
    else:
        run.access_gates()
    event('CL807_END', dict(phase=args.op, status='completed', wave_sha256=args.wave_sha))


if __name__ == '__main__':
    main()
