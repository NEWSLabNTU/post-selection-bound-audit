"""One original-domain process. Only the issuer supplies the verified release
digest to launch_NODE_A. No user-selected input paths, issuance or fallback.
"""
from importlib import import_module

from . import custody_i as c
from .port_i import AttachedFit
from ... import wire29h as w

_acts = import_module('.29k.sealed_k_acts', __package__)
_RUN = 'WF-P12-31F'
_SCOPE = 'P12-WOMD-Wayformer-mechanism-second-use'


class Keeper:
    """Input: a consuming zero-argument function from the original process owner.
    It authenticates this worker and the approved execution, blocks network and
    unapproved inputs, and returns an already verified mapping for this process.
    complete_no_label is scoped to entire objects, including unselected members.
    Descendant proofs cover only the hashes selected by the authorized readers
    along exactly the declared manifest/index ancestry.
    """
    def __init__(self, take_verified):
        self._take = take_verified
        self._approved = None
        self._used = set()

    def take_scope(self, scope, pid, exe, lock, manifest, build, roles):
        take, self._take = self._take, None
        w.need(callable(take) and self._approved is None, 'WF_HANDOVER')
        release = take()
        w.exact(release, 'scope pid executable lock manifest build complete_no_label', 'WF_DECISION')
        w.need(type(release['pid']) is int and (release['scope'], release['pid'], release['executable'],
               release['lock'], release['manifest'], release['build']) ==
               (scope, pid, exe, lock, manifest, build) and scope == c.SCOPE
               and lock == w.CODE_LOCK and manifest == c.R['manifest_pin'] and build == c.R['build'],
               'WF_CURRENT')
        whole = release['complete_no_label']
        w.need(type(whole) is dict and roles == c.ROLES and set(whole) == set(roles), 'WF_SCOPE_ROLES')
        src, pins = c.R['code'], c.R['pins']
        # These are identities, never evidence of label freedom by themselves.
        # The independent release must have attested exactly these complete chains.
        history = (pins['cache'], src['history'], src['storage'])
        ledger = (pins['F'], pins['cache'], src['ledger'], src['storage'], src['adapter'])
        expected = {'stage': (pins['stage'],build), 'excluded': (pins['excluded'],build),
                    'configuration': (pins['F'],manifest), 'history-index': history, 'history': history,
                    'ledger-header': ledger, 'ledger-index': ledger, 'trajectory': ledger}
        w.need(whole == expected, 'WF_SCOPE_SOURCE')
        self._approved = frozenset(whole)
        return True

    def prove_whole(self, scope, role, name, h, path):
        w.need(self._approved is not None and scope == c.SCOPE and role in self._approved
               and name not in self._used and w.pin(h), 'WF_ROLE')
        fixed = c.R['fixed']
        if role in ('stage','excluded','configuration','history-index'):
            key, label = {'stage':('stage','stage'), 'excluded':('excluded','excluded'),
                          'configuration':('F','F.json'), 'history-index':('cache','cache/INDEX.json')}[role]
            w.need((name,h,path) == (label,c.R['pins'][key],fixed[key]), 'WF_FIXED')
        elif role == 'history':
            w.need(name.startswith('cache/') and name.endswith('.npz') and w.pin(name[6:-4])
                   and path == fixed['cache'].rsplit('/',1)[0] + '/' + name[6:], 'WF_HISTORY_PATH')
        else:
            parts = name.split('/')
            w.need(len(parts)==3 and parts[0] in w.SEEDS and parts[1]=='ledger', 'WF_LEDGER_ID')
            seed, _, leaf = parts
            if role == 'trajectory':
                w.need(leaf.endswith('.npz') and w.pin(leaf[:-4]), 'WF_TRAJECTORY')
            else:
                allowed = {'ledger-header':'HEADER.json','ledger-index':'INDEX.json'}
                w.need(leaf == allowed[role], 'WF_LEDGER_LEAF')
            w.need(path == c.R['roots'][seed]+'/'+leaf, 'WF_LEDGER_PATH')
        self._used.add(name)
        return True


class Inputs:
    """One cell. Supply the original generator, combiner and paired downstream.
    The combiner can call inputs.fit.current(outer) during its live fold only.
    """
    def __init__(self, take_verified):
        self.view = c.Origin(Keeper(take_verified))
        self.fit = AttachedFit()

    def run(self, common, generate, combiner, downstream, report):
        # common.four starts its meter BEFORE read_cell. No duplicate projection.
        return common.four(self.view.read_cell, self.view, generate, self.fit,
                           combiner, downstream, report)


def wayformer_31f(measured_next, *, keeper, wf_site_l, first_buffers, bank, ids, eng,
                  root, name, bind, pair_store, bound, reduced, protected_writer, wf_history=None):
    """Run inside the admitted holder. All inputs and the destination belong to it.

    Preload wayformer_sources and the original Cursor and writer modules before
    intake. Supply the holder's scoped keeper, authenticated first-read bytes
    by tag, a deferred one-scan bank and the shared draw and engine objects.
    Optional history must already be authenticated for this scope.
    """
    wf = measured_next.wayformer_sources()
    w.need(type(keeper) is MechanismKeeper and _acts.Origin is wf.Origin,
           'WF_SECOND_USE_KEEPER')
    tags = measured_next.c.TAGS
    w.need(set(first_buffers) == set(tags), 'WF_FIRST_TAGS')
    cursors = {t: wf_site_l.Cursor(first_buffers[t]) for t in tags}
    data, origin, _ = measured_next.only_once(wf.Origin(keeper))()
    cell = measured_next.link.project(data)
    del data
    measured_next.link.bind_view(cell, origin)
    if callable(bank):
        w.need(bank == keeper._target_bank, 'WF_NATIVE_PROVIDER')
        bank = bank(origin)
    w.need(tuple(item[1] for item in bank) == origin.pins, 'WF_BANK_ANCHORS')
    keeper.journal('stage', 'prepare')
    prepared = wf.prep.prepare(cell, bank)
    keeper.journal('stage', 'mechanism')
    out, reports = measured_next.mechanism(prepared, ids, cursors, origin, eng,
                                           wf_history=wf_history)
    keeper.journal('stage', 'write')
    wf.writer.write(root, name, out, bind, measured_next=measured_next,
                    pair_store=pair_store, bound=bound, reduced=reduced)
    keeper.journal('stage', 'summary')
    return measured_next.packets.receive_summary(reports, protected_writer)


class MechanismKeeper:
    """The ledger handover alone cannot open targets. Only launch_NODE_A binds
    the independently approved, single shared native traversal.
    """
    take = _acts.Keeper.take

    def __init__(self, take_verified, *, approved_scope, approved_release):
        w.need(w.uid(approved_scope) and approved_scope not in (c.SCOPE, _acts.PURPOSE)
               and w.pin(approved_release), 'WF_SECOND_USE_BINDING')
        self._take = take_verified
        self._expected = approved_scope, approved_release

    def begin(self):
        consume, self._take = self._take, None
        w.need(callable(consume), 'WF_HANDOVER')
        k = _acts
        w.need(k.c is c and k.w is w, 'WF_SOURCE_PACKAGE')
        pid, exe = c.process()
        current = consume()
        w.exact(current, 'scope pid executable lock manifest build complete_no_label journal release',
                'WF_DECISION')
        w.need(c.process() == (pid, exe) and type(current['pid']) is int
               and w.uid(current['scope']) and w.pin(current['release'])
               and (current['scope'], current['release']) == self._expected
               and (current['pid'], current['executable'], current['lock'],
                    current['manifest'], current['build']) ==
                   (pid, exe, w.CODE_LOCK, k.R['manifest_pin'], k.R['build']), 'WF_CURRENT')
        w.need(type(current['complete_no_label']) is dict
               and current['complete_no_label'] == k.policy()
               and callable(current['journal']), 'WF_SCOPE_SOURCE')
        self.used = set()
        self.journal = current['journal']
        self.code, self.refs = k.verified_software(self.take)
        stage, excluded = (self.take(role, k.R['fixed'][role], k.R['pins'][role])
                           for role in k.ROOTS[:2])
        self.binding = c.identities(stage, excluded)
        if hasattr(self, '_grant'):
            self._metadata = stage, excluded
        return self.binding

    def run_NODE_A(self, measured_next, *, first_buffers, bank, root, bind, wf_history=None):
        """Call in the admitted holder with the original team already started.
        The holder preloads the pinned modules, owns both input buffers and logs
        target access. This entry never invokes the first-read dispatcher.
        """
        import wf_site_l
        from wf16 import bound, output, pair_store, reduced

        wf = measured_next.wayformer_sources()
        pair_store.private(root)
        ids = measured_next.link.paired_h.schedule(_acts.wf.COUNTS[2])

        def protected_writer(projection):
            output.write(root, 'WF_P12_SUMMARY.bin', reduced.dump(projection), bind)
            return True

        with measured_next.Engine31H2() as eng:
            return wf.run_owner(
                measured_next, keeper=self, wf_site_l=wf_site_l, first_buffers=first_buffers,
                bank=bank, ids=ids, eng=eng, root=root, name='WF_P12_MECHANISM.bin',
                bind=bind, pair_store=pair_store, bound=bound, reduced=reduced,
                protected_writer=protected_writer, wf_history=wf_history)

    def _live(self, ticket):
        # The original cursor calls this before each read and on exact EOF.
        import os
        w.need(ticket is self._ticket and ticket.unopened is self and self.state == 'opening'
               and ticket.pid == os.getpid() and ticket.purpose == _SCOPE
               and ticket.seeds == w.SEEDS and ticket.release == self._expected[1],
               'WF_MECHANISM_ACCESS')

    def claim_bound_scan_once(self, ticket, rows):
        from wf16 import cursor
        self._live(ticket)
        w.need(rows is self._rows and not hasattr(self, '_cursor'), 'WF_ONE_SCAN')
        self._cursor = cursor.Cursor(self, ticket, self._records, self._writer)
        return self._dataset, self._cursor

    def _target_bank(self, origin):
        """One authorized native traversal shared by all three original axes."""
        from hashlib import sha256
        import os
        import time
        from types import SimpleNamespace
        from wf16 import bound, cursor, native_provider, operator_main, p5_cpu, site_calls

        grant = self._grant
        w.need(self._expected[0] == _SCOPE and not hasattr(self, '_ticket')
               and self.binding.roster_pin == grant['roster'], 'WF_SHARED_ROSTER')
        stage, excluded = self._metadata
        del self._metadata
        self.journal('request', 'source-locators-and-exclusions')
        self._records = cursor.registry(
            stage, excluded, bound.read(bound.REL, cursor.RELEASE),
            bound.read(bound.F9 / 'start.json', cursor.WF9_START, private=True))
        self.journal('verified', 'source-locators-and-exclusions')
        anchors = {a.superset_index: a for a in origin.anchors}
        order = sha256()
        self._rows = []
        for rec in self._records:
            order.update(cursor.wire([rec.i, rec.sid, rec.ego, rec.excluded, rec.digest]))
            row = dict(superset_index=rec.i, scenario_id=rec.sid, sdc_id=rec.ego,
                       cached=not rec.excluded)
            w.need((rec.i in anchors) == row['cached'], 'WF_ORIGINAL_SUBSET')
            if row['cached']:
                a = anchors[rec.i]
                w.need((a.key, a.center_id, a.frame) == (rec.sid, rec.ego, 20), 'WF_ORIGINAL_ANCHOR')
                row['anchor_us'] = a.anchor_us
            self._rows.append(row)
        w.need(tuple(r.sid for r in self._records if not r.excluded) == origin.axis
               and order.hexdigest() == grant['source_order'],
               'WF_ORIGINAL_AXIS')
        self._writer, self._dataset = p5_cpu.dataset()

        # The API takes one seed for the dataset cursor. The grant and log cover
        # all three consumers of this one bank, without a first-read reservation.
        now = time.time_ns()
        w.need(grant['valid_from_ns'] <= now < grant['expires_ns'], 'WF_ACCESS_TIME')
        self.seed = cursor.SEEDS[0]
        # This identity binds the current native projection, never a first-read ticket.
        identity = cursor.sha(cursor.wire(self._rows))
        prelog = operator_main.record(self._root, 'prelog.json', dict(
            purpose=_SCOPE, seeds=cursor.SEEDS, scans=1, pid=os.getpid(), at=now,
            release=self._expected[1], roster=grant['roster'], identity=identity,
            source_order=grant['source_order'], first=grant['first'], plan_sha=grant['plan_sha']))
        self._ticket = SimpleNamespace(
            purpose=_SCOPE, seed=self.seed, seeds=w.SEEDS, unopened=self, pid=os.getpid(),
            release=self._expected[1], digest=prelog, roster=grant['roster'], identity=identity)
        ports = site_calls.QualificationPorts()
        ports.original, ports._reservation = self, self._ticket
        self.state = 'opening'
        provider = native_provider.NativeProvider(ports, self.seed, self)
        self.journal('request', 'shared-target')
        bank = []
        self.windows = 0
        for rec, (sid, _, y) in zip(self._records, provider.scan(self.seed, self._rows), strict=True):
            w.need(rec.sid == sid and (y is None) == rec.excluded, 'WF_NATIVE_ROW')
            if not rec.excluded:
                mm = y * 1000.
                mm.setflags(write=False)
                bank.append((sid, anchors[rec.i].window_id, mm))
                self.windows = len(bank)
        self.state = 'exhausted'
        w.need(provider.state == 'scanned' and provider.final == origin.axis
               and self._cursor._state == 'closed' and self._eof['prelog'] == prelog
               and self._source_order == grant['source_order']
               and self._eof['identity'] == identity and self._eof['roster'] == grant['roster'],
               'WF_NATIVE_EOF')
        self.journal('verified', 'shared-target')
        return tuple(bank)


def _failure(root, exc, release):
    """Evidence only. Called after an exception; nothing here is read by the computation."""
    import sys
    import time
    import traceback
    from wf16 import operator_main
    errors, seen = [], set()
    gap = {}
    while exc is not None and id(exc) not in seen:
        seen.add(id(exc))
        if type(exc) is ValueError and exc.args == ('training-gap',) and hasattr(exc, 'training_gap_rows'):
            gap['training_gap_rows'] = exc.training_gap_rows
        errors.append(dict(type=type(exc).__name__, message=str(exc)[:4000],
                           frames=[[f.filename, f.lineno, f.name]
                                   for f in traceback.extract_tb(exc.__traceback__)]))
        exc = exc.__cause__ or exc.__context__
    try:
        operator_main.record(root, 'failure.json', dict(at=time.time_ns(), release=release, errors=errors, **gap))
    except Exception:
        traceback.print_exc(file=sys.stderr)


def launch_NODE_A(approved_release):
    """Only the original holder calls this with the externally authenticated
    digest of the current decision. The grant is neither discovered nor issued
    here. The holder pins this entry and original_release before import.
    """
    import os
    import sys
    import time
    from functools import partial
    from pathlib import Path

    pid, exe = c.process()
    os.umask(0o077)
    base = Path.cwd()
    sys.path.insert(0, str(base))
    from wf16 import original_release as issuer

    w.need(base == issuer.HOME / (_RUN + '.entry') and w.pin(approved_release),
           'WF_RELEASE_ROOT')
    grant = c.document(issuer.exact(issuer.HOME / (_RUN + '.grant.json'), approved_release))
    seeds = tuple(map(int, w.SEEDS))
    tags = tuple(s[-2:] for s in w.SEEDS)
    decision = grant['B']
    w.exact(decision, 'decision scope record seeds shared_scans', 'WF_SECOND_USE_DECISION')
    w.need(grant['operator'] == issuer.OWNER and grant['run'] == _RUN
           and grant['role'] == _SCOPE and grant['status'] == 'ACTIVE_ONCE'
           and grant['host'] == os.uname().nodename and grant['uid'] == os.geteuid()
           and grant['valid_from_ns'] <= time.time_ns() < grant['expires_ns']
           and grant['additional_purposes'] == [] and grant['downstream_release'] is False
           and decision['decision'] == 'APPROVED' and decision['scope'] == _SCOPE
           and decision['seeds'] == list(seeds) and type(decision['shared_scans']) is int
           and decision['shared_scans'] == 1 and w.pin(decision['record'])
           and len(set(decision['record'])) > 1, 'WF_SECOND_USE_ONLY')
    plan = grant['plan']
    w.need(plan['code_root'] == str(base) and issuer.sha(issuer.wire(plan)) == grant['plan_sha'],
           'WF_RELEASE_PLAN')
    code = plan['code']
    common = 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py'
    site = 'cl1328_wf_origin/aux_29l/site_only/wf_site_l.py'
    request = 'cl1329_keyan11/aux_29l/request_wf29l.py'
    library = 'cl_supp04_paired_futures_20261229/cpu31/libpaired_cpu.so'
    w.need({common, site, request, library, 'wf16/original_release.py',
            Path(__file__).relative_to(base).as_posix()} <= code.keys()
           and Path(issuer.__file__) == base / 'wf16/original_release.py', 'WF_PROGRAM_SET')
    for name, digest in code.items():
        path = base / name
        w.need(path.is_relative_to(base) and '..' not in path.parts
               and path.relative_to(base).as_posix() == name
               and (path.suffix == '.py' or name in (
                   library, 'cl_supp04_paired_futures_20261229/records/fit.tsv')), 'WF_CODE_PATH')
        issuer.exact(path, digest)

    sys.path[:0] = [str((base / p).parent) for p in (common, site, request)]
    from wf16 import bound, cursor, native_provider, operator_main, origin, output, pair_store
    from wf16 import p5_cpu, receipts, reduced, site_calls
    import wf_site_l
    import measured_next as m

    origin._runtime()
    pair_store.private(base)
    w.need(exe == p5_cpu.PY == receipts.PY and seeds == cursor.SEEDS == receipts.SEEDS
           and m.ROOT == base and m.c.TAGS == tags
           and m.wayformer_sources().MechanismKeeper is MechanismKeeper
           and Path(m.__file__) == base / common and Path(wf_site_l.__file__) == base / site
           and Path(wf_site_l.request.__file__) == base / request, 'WF_BOUND_MODULES')
    for name, module in tuple(sys.modules.items()):
        if name == 'wf16' or name.startswith('wf16.'):
            w.need(Path(module.__file__).relative_to(base).as_posix() in code, 'WF_NATIVE_SOFTWARE')
    whole = {role: tuple(chain) for role, chain in grant['complete_no_label'].items()}
    w.need(whole == _acts.policy() and grant['lock'] == w.CODE_LOCK
           and grant['manifest'] == _acts.R['manifest_pin'] and grant['build'] == cursor.BUILD
           and grant['build'] == _acts.R['build'] and grant['locators'] == cursor.RELEASE
           and grant['exceptions'] == cursor.WF9_START
           and set(grant['first']) == set(tags) and all(map(receipts.digest, grant['first'].values()))
           and len(set(grant['first'].values())) == len(tags)
           and receipts.digest(grant['roster']) and receipts.digest(grant['source_order']),
           'WF_BOUND_INPUTS')

    root = pair_store.fresh(issuer.HOME, _RUN)
    files = {}
    rc = 1
    keeper = None
    try:
        with (root / 'access.tsv').open('xb', buffering=0) as log:
            def journal(event, role):
                line = f'{time.time_ns()}\t{event}\t{role}\n'.encode('ascii')
                w.need(log.write(line) == len(line), 'WF_ACCESS_LOG')
                if role == 'shared-target':
                    os.fsync(log.fileno())

            def take_verified():
                w.need(c.process() == (pid, exe), 'WF_HOLDER_PID')
                return dict(scope=grant['role'], pid=pid, executable=exe, lock=grant['lock'],
                            manifest=grant['manifest'], build=grant['build'],
                            complete_no_label=whole, journal=journal, release=approved_release)

            keeper = MechanismKeeper(take_verified, approved_scope=_SCOPE,
                                     approved_release=approved_release)
            keeper._grant, keeper._root = grant, root
            with m.link.paired_h.prestart(workers=8):
                w.need(grant['valid_from_ns'] <= time.time_ns() < grant['expires_ns'], 'WF_INPUT_TIME')
                first_buffers = {}
                for tag, seed in zip(tags, seeds, strict=True):
                    src = bound.ROOT / operator_main.unit(seed) / 'private' / 'REDUCED.bin'
                    journal('request', 'first-' + tag)
                    first_buffers[tag] = bound.read(src, grant['first'][tag], private=True)
                    journal('verified', 'first-' + tag)
                w.need(keeper.run_NODE_A(m, first_buffers=first_buffers, bank=keeper._target_bank,
                                      root=root, bind=partial(operator_main.attach, root, files))
                       is True, 'WF_SUMMARY_RECEIPT')
            journal('complete', 'mechanism')
            os.fsync(log.fileno())
        rc = 0
    except BaseException as exc:
        _failure(root, exc, approved_release)
        raise
    finally:
        scan = getattr(keeper, '_cursor', None)
        operator_main.record(root, 'exit.json', dict(
            rc=rc, at=time.time_ns(), windows=getattr(keeper, 'windows', 0),
            scenes=getattr(scan, '_full', 0),
            exceptions=getattr(scan, '_bits', 0), release=approved_release,
            plan_sha=grant['plan_sha'], files=files))
    return rc
