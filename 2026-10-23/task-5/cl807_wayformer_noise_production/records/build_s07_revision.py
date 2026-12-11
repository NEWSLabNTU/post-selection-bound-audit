"""Build code/run_cl807_s07.py from run_cl807_r2.py (41dddca1) by exact, counted replacements (dispatch 46d78c38 s3)."""
from hashlib import sha256
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
SOURCE = TASK / 'code/run_cl807_r2.py'
TARGET = TASK / 'code/run_cl807_s07.py'
SOURCE_SHA = '41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32'
GATES = '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'

raw = SOURCE.read_bytes()
if sha256(raw).hexdigest() != SOURCE_SHA:
    raise SystemExit('source entry digest differs')
text = raw.decode('utf-8')

NEW_METHODS = '''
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
'''

EDITS = [
    ("from wfledger.history import load_cache_index, load_window\n",
     "from cl807_shard_records import (assigned, check_directory, clear_stale, commit_record, load_record, make_record,\n"
     "                                 merge_scope, record_name, scope_list)\n"
     "from wfledger.history import load_cache_index, load_window\n"),
    ("SEED = 20261006\n", "SEED = 20261007\n"),
    ("DISPATCH_SHA = '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0'\n",
     "DISPATCH_SHA = '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0'\n"
     f"GATES_DISPATCH_SHA = '{GATES}'\n"),
    ("             'r4 only authorises the 20261006 rehearsal; full positive wave needs its own release identity')\n",
     "             'this seed-bound gate revision accepts only the 20261007 WAVE; production needs its own release identity')\n"),
    ("        need((doc['dispatch_sha256'], doc['volume_sha256']) == (DISPATCH_SHA, VOLUME_SHA), 'release bytes differ')\n",
     "        need((doc['dispatch_sha256'], doc['volume_sha256'], doc['gates_dispatch_sha256'])\n"
     "             == (DISPATCH_SHA, VOLUME_SHA, GATES_DISPATCH_SHA), 'release bytes differ')\n"),
    ("        json_new(self.records / 'cpu_training_measured.json', dict(samples=floor.samples, maximum_ratio=floor.maximum))\n",
     "        json_new(self.records / 'cpu_training_measured.json', dict(samples=floor.samples, maximum_ratio=floor.maximum))\n"
     + NEW_METHODS),
    ("    child = sub.add_parser('share')\n",
     "    shard_parser = sub.add_parser('cpu-shard')\n"
     "    shard_parser.add_argument('shard', type=int)\n"
     "    shard_parser.add_argument('shards', type=int)\n"
     "    shard_parser.add_argument('--scopes', choices=('rehearsal', 'production', 'both'), default='both')\n"
     "    merge_parser = sub.add_parser('cpu-merge')\n"
     "    merge_parser.add_argument('shards', type=int)\n"
     "    merge_parser.add_argument('--scopes', choices=('rehearsal', 'production', 'both'), default='both')\n"
     "    child = sub.add_parser('share')\n"),
    ("    elif args.op == 'zero':\n",
     "    elif args.op == 'cpu-shard':\n"
     "        run.cpu_shard(args.shard, args.shards, args.scopes)\n"
     "    elif args.op == 'cpu-merge':\n"
     "        from cl807_fixtures import fixture_window\n"
     "        run.cpu_merge(fixture_window(), args.shards, args.scopes)\n"
     "    elif args.op == 'zero':\n"),
]

for old, new in EDITS:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f'expected exactly one occurrence, found {count}: {old[:70]!r}')
    text = text.replace(old, new)

data = text.encode('utf-8')
with TARGET.open('xb') as handle:
    handle.write(data)
print('run_cl807_s07.py', sha256(data).hexdigest(), len(data))
