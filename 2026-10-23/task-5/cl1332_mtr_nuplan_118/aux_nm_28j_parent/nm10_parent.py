"""N10 local adapter for 118 chain_r2. No I/O, launch, scoring or new certificate.

Caller supplies independently authenticated buffers from the SAME order and
custody. The queue pin is the issuer's. The existing Scope uses checkpoint,
listing and formal job SHA256 as weights, inputs and main_reference here.
Other Scope fields and Item.coverage remain the issuer's identities, not
deduced from summary counts. A task name is not a job name. Only the selected
ledger lane counts. The old receiver is supplied unmodified as nm10_i.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
import re
import nm10_i as old

PROGRAM = {
    'ledger_4090_r3.py': 'b98bcae8e26bd6cac6a4e3076601a4f3018590922f564bde8ed3f058c2f87865',
    'readback_ledger.py': '537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790',
    'judge_noise_prod.py': 'acc50d0505a8ddff5a28f86d332f41e675c570176b69cc3127c518740e3984e2',
    'compare_ledgers.py': '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d',
    'noise_rows.py': '2c032be31edcaffa6e386410259c72f14bc9f76b9d5771ace5a989d0b3fa9475',
    'cl286_forward.py': '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2',
}


def digest(data):
    return sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def same(a, b):
    return type(a) is type(b) and a == b


def matches(d, **fields):
    return isinstance(d, dict) and all(k in d and same(d[k], v) for k, v in fields.items())


def identifier(x):
    return type(x) is str and bool(x.strip()) and x == x.strip()


def pin(x):
    return type(x) is str and bool(re.fullmatch('[0-9a-f]{64}', x))


def cardinal(x):
    return type(x) is int and x >= 0


def parse(raw):
    def pairs(items):
        data = dict(items)
        require(len(data) == len(items), 'DUPLICATE_FIELD')
        return data
    return json.loads(raw, object_pairs_hook=pairs)


def core(job):
    return digest(json.dumps({k: v for k, v in job.items() if k != 'release'},
                             sort_keys=True, separators=(',', ':')).encode())


@dataclass(frozen=True, repr=False)
class Job:
    origin: tuple
    task: str
    lane: str
    item: object        # None means external formal anchor
    sha: str
    info: dict


@dataclass(frozen=True, repr=False)
class Ledger:
    job: Job
    summary: dict
    header: dict


@dataclass(frozen=True, repr=False)
class Readback:
    job: Job
    task: str
    summary: dict


@dataclass(frozen=True, repr=False)
class Verdict:
    zero: Job
    passed: bool
    cause_needed: bool


class Receiver:
    """Use one per authenticated seed/order. Input identifiers and paths stay in memory."""
    def __init__(self, scope, queue_raw, queue_pin, listing_raw):
        require(type(scope) is old.Scope and scope.domain == 'MTR/nuPlan/dev'
                and scope.seed in old.SEEDS and all(identifier(x) for x in vars(scope).values())
                and all(pin(x) for x in (scope.weights, scope.inputs, scope.main_reference)), 'SCOPE')
        require(digest(queue_raw) == queue_pin, 'QUEUE_SHA')
        q = parse(queue_raw)
        self.seed = 20261000 + int(scope.seed)
        require(matches(q, schema='cl829-mtr-118-queue-v1', seed=self.seed), 'QUEUE_SEED')
        self.q, self.scope, self.origin = q, scope, (scope, queue_pin)
        self.tasks = {t['name']: t for t in q['tasks']}
        require(len(self.tasks) == len(q['tasks']), 'DUPLICATE_TASK')
        require(digest(listing_raw) == scope.inputs, 'LIST_SHA')
        self.rows = [parse(x) for x in listing_raw.decode('utf-8').splitlines()]
        ids = [x['window_id'] for x in self.rows]
        require(ids and all(identifier(k) for k in ids) and len(ids) == len(set(ids)), 'WINDOWS')
        self.rank = {k: i for i, k in enumerate(sorted(ids, key=lambda k: k.encode('utf-8')))}
        for i, row in enumerate(self.rows):
            k, n = row['n_slots'], row['n_candidates']
            require(matches(row, index=i, all_equal=True) and cardinal(k) and k > 0
                    and cardinal(n) and (not n or k == 32), 'WINDOW_SPEC')

    def _variant(self, name, lane, kind):
        t = self.tasks.get(name)
        require(matches(t, kind=kind) and lane in t['on'], 'TASK')
        return t['on'][lane]

    def _tool(self, path, name):
        require(path.rsplit('/', 1)[-1] == name
                and self.q['files'].get(path) == PROGRAM[name], 'PROGRAM')

    def _bound(self, job):
        require(type(job) is Job and job.origin == self.origin, 'OTHER_SCOPE')

    def _base(self, j):
        require(matches(j, schema='cl829-mtr-ledger-job-v1', seed=self.seed, mode='real',
                        packing='formal', order='natural', selection='all', batch=128,
                        windows_jsonl_sha256=self.scope.inputs, windows_total=len(self.rows),
                        checkpoint_sha256=self.scope.weights), 'JOB_SCOPE')

    def main(self, external_task, job_raw):
        """An externally accepted main JOB is only a reference for readback and gates."""
        j = parse(job_raw)
        require(digest(job_raw) == self.scope.main_reference and
                matches(self.tasks.get(external_task), kind='external') and
                matches(j, kind='ledger', purpose='production') and
                not {'method','amplitude_index','zero'}.intersection(j), 'MAIN')
        self._base(j)
        return Job(self.origin, external_task, '', None, self.scope.main_reference, j)

    def noise(self, item, index, done, job_raw, release, release_document):
        """Bind one ledger to the lane actually chosen. No global queue completion needed."""
        require(type(item) is old.Item and item.family in old.FAMILIES and
                item.amplitude in ('POS', 'ZERO') and identifier(item.coverage), 'ITEM')
        zero = item.amplitude == 'ZERO'
        require(not zero or item.family in old.GATES, 'ZERO_RULE')
        require(cardinal(index) and index < (2 if item.family == 'N2' else 4), 'INDEX')
        lane = done['lane']
        require(lane in ('gpu0','gpu1') and matches(done, task=item.name, rc=0)
                and done.get('pass') is True, 'LEDGER_EXIT')
        v = self._variant(item.name, lane, 'ledger')
        h, j = digest(job_raw), parse(job_raw)
        require(h == v['job_sha256'] == self.q['files'][v['job']]
                and h != self.scope.main_reference, 'LANE_JOB')
        self._tool(v['program'], 'ledger_4090_r3.py')
        self._base(j)
        require(matches(j, kind='noise', method=item.family, zero=zero, amplitude_index=index,
                        purpose='check' if zero else 'production', gpu_uuid=self.q['cards'][lane]),
                'NOISE_ROLE')
        require(v['release'] == j['release'] and core(j) == v['job_core_sha256'] and
                matches(release, schema='cl829-mtr-ledger-release-v1', seed=self.seed,
                        job_core_sha256=core(j), release_doc_sha256=digest(release_document))
                and h.encode() in release_document, 'RELEASE')
        return Job(self.origin, item.name, lane, item, h, j)

    def layout(self, job):
        self._bound(job)
        result = []
        for row in self.rows:
            k, n = row['n_slots'] - 1, row['n_candidates']
            count = k * n if job.info.get('method') in ('N1','N1b') else 1 + k + k * n
            if count:
                key = row['window_id']
                result.append((key, self.rank[key], count))
        return result

    def _metadata(self, job, d):
        j = job.info
        if job.item is None:
            require(d == {}, 'MAIN_NOISE')
            return
        require(matches(d, method=j['method'], amplitude_index=j['amplitude_index'], zero=j['zero'],
                        windows_numbered=len(self.rows), noise_rows_sha256=PROGRAM['noise_rows.py'],
                        cl286_forward_sha256=PROGRAM['cl286_forward.py']), 'NOISE_HEADER')

    def ledger(self, job, header_raw, result):
        """Original writer's HEADER bytes + RESULT. No readback or other job required."""
        self._bound(job)
        require(job.item is not None, 'MAIN_AS_NOISE')
        h, j, r, layout = parse(header_raw), job.info, result, self.layout(job)
        n, a = len(layout), sum(x[2] for x in layout)
        require(matches(r, job=j['name'], job_sha256=job.sha, header_sha256=digest(header_raw),
                        complete=True, written=n, windows=n, actions=a, missing=0, labels_read=False,
                        program_sha256=PROGRAM['ledger_4090_r3.py']) and pin(r['ledger_jsonl_sha256']),
                'RESULT')
        k = r['kept_from_before']
        require(cardinal(k) and k <= n and cardinal(j['workers']) and j['workers'], 'KEPT')
        nw = min(j['workers'], max(1, n-k))
        require(len(r['worker_rc']) == len(r['workers']) == nw and
                all(same(rc, 0) for rc in r['worker_rc']) and
                all(matches(w, index=i, error=None) for i,w in enumerate(r['workers'])), 'WORKERS')
        require(matches(h, version='mtr-query-ledger-1', kind='noise', packing='formal', batch_size=128,
                        order='natural', strict_determinism=j['strict'], job_sha256=job.sha,
                        input_producer=j['input_producer'], cache_header_sha256=self.scope.inputs,
                        scientific_ledger=not j['zero'], ledger_jsonl_sha256=r['ledger_jsonl_sha256'])
                and h['code'].get('ledger_4090_r3.py') == r['program_sha256']
                and matches(h['model'], checkpoint_sha256=self.scope.weights)
                and matches(h['flags'], device_name=j['gpu_name'], mode='real',
                            deterministic_algorithms=j['strict']) and
                identifier(h['flags'].get('matmul_precision')), 'HEADER')
        require(h['window_order'] == [x[0] for x in layout], 'NATURAL_ORDER')
        self._metadata(job, h['noise'])
        return Ledger(job, r, h)

    def _cpu(self, done, tool, nargs, outputs):
        t = self._variant(done['task'], 'cpu', 'command')
        cmd = t['cmd']
        require(done['lane'] == 'cpu' and len(cmd) == nargs+3 and
                cmd[:2] == self.q['python']+['-B'], 'CPU_COMMAND')
        self._tool(cmd[2], tool)
        require(cmd[-1] in outputs, 'OUTPUT_ROLE')
        return t['needs'], cmd[3:], outputs[cmd[-1]]

    def readback(self, job, done, outputs):
        """Index by original command destination. Handle external main separately."""
        self._bound(job)
        needs, args, x = self._cpu(done, 'readback_ledger.py', 7, outputs)
        require(needs == [job.task], 'READBACK_ARGS')
        require(done.get('pass') is True and same(done['rc'],0)
                and x.get('pass') is True, 'READBACK_EXIT')
        j, layout = job.info, self.layout(job)
        n, total = len(layout), sum(r[2] for r in layout)
        choices = ([job.sha] if job.item is None else
                   [v['job_sha256'] for v in self.tasks[job.task]['on'].values()])
        require(sorted(args[1].split(',')) == sorted(choices) and job.sha in choices and
                args[0] == j['out'] and args[2:-1] == [j['windows_jsonl'],self.scope.inputs,
                                                        str(n),str(total)], 'READBACK_ARGS')
        require(matches(x, n_problems=0, problems=[], windows=n, actions=total,
                        job_sha256=job.sha, packing='formal', checkpoint_sha256=self.scope.weights,
                        device=j['gpu_name']) and pin(x['ledger_jsonl_sha256']), 'READBACK')
        self._metadata(job, x['noise'])
        return Readback(job, done['task'], x)

    def member(self, ledger, read, sides, angles):
        """Join full readback with existing side projections and independently registered counts.

        The caller, not this adapter, authenticates that the side buffers came
        from this exact indexed ledger. No shards, draw vectors or predictions
        are accessed. Missing coverage must not be synthesized from a total.
        """
        job = ledger.job
        self._bound(job)
        require(job.item is not None and read.job == job and
                read.summary['ledger_jsonl_sha256'] == ledger.summary['ledger_jsonl_sha256']
                and read.summary['noise'] == ledger.header['noise'], 'JOIN')
        require(sides is not None and angles is not None, 'PENDING_SIDE')
        layout = self.layout(job)
        require(list(sides) == [k for k,_,_ in layout] and set(angles) == set(sides), 'SIDE_KEYS')
        j = job.info
        for k,rank,n in layout:
            s = sides[k]
            require(matches(s, seed=self.seed, checkpoint_sha256=self.scope.weights,
                            n_actions=n, packing='formal', batch_size=128, strict=j['strict']), 'SIDE')
            require(cardinal(angles[k]) and matches(s['noise'], window_ordinal=rank, n_angles=angles[k],
                    method=j['method'], amplitude_index=j['amplitude_index'], zero=j['zero']), 'DRAW')
            require((s['noise']['vectors_sha256'] is None if j['zero'] else
                     pin(s['noise']['vectors_sha256'])), 'VECTOR_ROLE')
            batches = [min(128,n-i) for i in range(0,n,128)]
            require(all(cardinal(b) for b in s['batches']) and s['batches'] == batches, 'TAIL')
        return old.Member(self.scope, job.item, 'noise', job.sha, True, True)

    def gate(self, main, zero, done, outputs):
        """The two original command parents suffice. No zero readback or positives needed."""
        self._bound(main.job)
        self._bound(zero)
        require(main.job.item is None and zero.item is not None and zero.item.amplitude == 'ZERO'
                and main.job.info['out'] != zero.info['out'], 'GATE_ROLES')
        needs, args, g = self._cpu(done,'judge_noise_prod.py',6,outputs)
        rule = old.GATES[zero.item.family]
        layout = self.layout(zero)
        n, total = len(layout), sum(x[2] for x in layout)
        require(sorted(needs) == sorted([zero.task,main.task]) and
                args[:-1] == [rule,main.job.info['out'],zero.info['out'],str(n),str(total)], 'GATE_ARGS')
        require(matches(g, gate=rule) and matches(g['counts'],windows=n,rows=total)
                and type(g['pass']) is bool and type(g['cause_needed']) is bool
                and done['pass'] is g['pass'] and same(done['rc'],0 if g['pass'] else 1), 'VERDICT')
        counts = g['counts']
        required = (('equal','windows_same_inputs') if rule=='V' else
                    ('input_differs','kept_order_changes','top1_changes','six_above_1mm',
                     'six_above_01mm','all64_above_1mm','all64_above_01mm','rows_failing'))
        require(all(cardinal(counts.get(k)) for k in required) and
                g['cause_needed'] is (rule == 'R' and counts['six_above_01mm'] > 0), 'CAUSE_FLAG')
        # Preserve the recorded outcome and its separate cause flag. No thresholding of trajectories.
        return Verdict(zero, g['pass'], g['cause_needed'])

    def join(self, use, reg, main, order, production, members, verdicts, permit=None, delivery=None):
        """Feed 28I only the original authority's batch. Never infer acceptance or permissions.

        production is the original, independently authenticated 28I projection.
        Its list must match the adapted members (arrival order may differ).
        Return follow-up duties alongside, even on a passing gate.
        """
        require(production.scope == self.scope and
                sorted(members,key=lambda m:m.item.name) ==
                sorted(production.members,key=lambda m:m.item.name), 'PRODUCTION_BINDING')
        gates, follow = [], []
        for v in verdicts:
            self._bound(v.zero)
            item = v.zero.item
            require(any(m.item == item and m.evidence == v.zero.sha for m in members),'GATE_MEMBER')
            gates.append(old.Gate(self.scope, production.key, item.name, v.zero.sha,
                                  old.GATES[item.family], v.passed))
            if v.cause_needed:
                follow.append(item.name)
        result = old.review_nm10(self.scope.seed,use,reg,main,order,production,tuple(gates),permit,delivery)
        return result, tuple(follow)
