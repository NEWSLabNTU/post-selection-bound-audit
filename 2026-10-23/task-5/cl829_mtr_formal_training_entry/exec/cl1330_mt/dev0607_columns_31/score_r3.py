"""Shared R3 dev score handoff. Use only inside the appointed holder's process.

fetch supplies ordinary approved sources/templates by T5-relative name. The caller
authenticates the two grants, the closed archive, live evidence and independent
approvals. No grant creation, station access, process launch or close-out here.
"""
from copy import deepcopy
import json
from pathlib import PurePosixPath
import re
from shlex import quote


ROOT = 'cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/'
START = ROOT + 'start_evidence_pc01/'
SOFTWARE = ('cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/'
            'step_q/locate_q3/step_q4/step_q7/py_30g/records/')
# Software baselines only (30I C5811 and C5814). Never carry over a live sample.
RUNTIMES = {
    '02_s06_score': ('06', 'a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5'),
    '04_s07_score': ('07', 'e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab'),
}


# This is part of the independently reviewed worker bytes, not a startup file.
# Preserve the R3 main, loader paths, score arguments, request and access checks.
# Neither score takes the F3 control callback, keeper, worker or authority.
SCORE_COLUMNS = r"""import os, runpy, sys
sys.argv = sys.argv[1:]
entry = sys.argv[0]
sys.path[0] = os.path.dirname(entry)

def projected(frame, event, value):
    if frame.f_code.co_name != "_table":
        return None
    gate = sys.modules.get("cl149_gate")
    src = sys.modules.get("f3_inputs")
    if gate is None or src is None or frame.f_code is not gate._table.__code__:
        return None
    matched = frame.f_back
    if matched.f_code is not gate.read_matched.__code__:
        return None
    source = matched.f_back
    if source.f_code is not src.load_sources.__code__ or source.f_back.f_code is not src.assemble.__code__:
        return None
    caller = source.f_back.f_back
    if (caller.f_code.co_filename != entry or caller.f_lineno not in (80, 138) or
            caller.f_code is not caller.f_globals["run"].__code__):
        return None
    fields = caller.f_locals
    req, inputs = fields["req"], fields["inputs"]
    if (fields["mode"] != "score" or req["split"] != "dev" or
            req["f3_inputs"]["sha256"] != "56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9" or
            source.f_locals["bindings"] is not inputs or
            (frame.f_locals["path"], frame.f_locals["expected"]) != tuple(inputs["files"]["matched"])):
        return None
    def project_matched(current, kind, rows):
        if kind == "return" and rows is not None:
            rows[:] = [{"recording_id": r["recording_id"], "vehicle_day": r["vehicle_day"]}
                       for r in rows]
        return project_matched
    frame.f_trace_lines = False
    return project_matched

sys.settrace(projected)
try:
    runpy.run_path(entry, run_name="__main__")
finally:
    sys.settrace(None)
"""


class Score:
    def __init__(self, step, root, fetch, *, sources29j, issue06_k):
        """Reuse the original program loaders, later-step desk and six-file interface."""
        suffix, runtime_pin = RUNTIMES[step]
        self.io = issue06_k
        need = self.io.need
        src = issue06_k.Sources(root, fetch)
        self.prep = src.load(281)
        self.reference = src.load(1397).checked_reference
        files = {n: src.checked(None, n) for n in (
            'prepare.py', 'desk29j.py', 'BINDINGS_0607.in.json', 'admin_link.py', 'receive06.py')}
        files[step + '.in'] = src.fetch(START + step + '.in')
        self.volume = src.load(6123)
        self.vol = self.volume.Volumes(sources29j, files, step)
        self.log_metadata = src.load(6129)._log
        self.step, self.row = step, self.vol.row
        self.desk = self.vol.desk
        self.index = self.desk.STEPS.index(step)
        self.ext = json.loads(files[step + '.in'])
        rows = json.loads(files['BINDINGS_0607.in.json'])['sequence']
        pack = src.fetch(ROOT + 'PACK.sha256')
        need(self.prep.sha(pack) == self.row['pack_sha256'], 'original pack')
        manifest = {n: h for h, n in (s.split('  ') for s in pack.decode().splitlines())}

        def original(row, role):
            name = row['step'] + '.' + role + '.in'
            buf = src.fetch(ROOT + 'review/' + name)
            need(self.prep.sha(buf) == manifest[name] == row['original']['../review/' + name],
                 'original ' + role)
            return json.loads(buf)

        self.refs = [original(row, 'bindings')['fixed'] for row in rows[:self.index + 1]]
        self.template = original(self.row, 'request')['UNISSUED_TEMPLATE']
        for role in ('worker', 'launch'):
            original(self.row, role)
        outer = src.fetch(START + 'outer.in')
        need(self.prep.sha(outer) == self.ext['outer'] == self.row['outer_sha256'], 'outer')
        probe = json.loads(outer)
        self.probe = probe['UNISSUED_ADAPTER'].encode('utf-8')
        need(self.prep.sha(self.probe) == probe['decoded_sha256'] == self.row['probe_bytes_sha256'],
             'start probe')
        runtime = src.fetch(SOFTWARE + 'RUNTIME_' + suffix + 'H.json')
        need(self.prep.sha(runtime) == runtime_pin, 'software baseline')
        self.runtime = json.loads(runtime)
        self.phase = 'new'

    def _take(self, expected):
        phase, self.phase = self.phase, 'stopped'
        self.io.need(phase == expected, 'sequence')

    def request(self, *, archive, previous, previous_request, score, packing_gate,
                raw, keeper, estimate, proof, now_ns):
        """Use the actual prior request, its reconciled primary and this seed's R3 access_gate."""
        self._take('new')
        need, desk = self.io.need, self.desk
        need(len(archive) == self.index, 'prior steps')
        self.archive = deepcopy(archive)
        for j, result in enumerate(self.archive):
            desk.reconcile(j, self.refs[j], result)
            if j:
                need(result['station'] > self.archive[j - 1]['station'], 'station order')
        prior = self.archive[-1]
        need(previous['reconciled'] is True and desk.digest(previous['desk_receipt'])
             and all(previous[k] == prior[k] for k in ('step', 'seed', 'request', 'station'))
             and self.io.digest(previous_request) == prior['request'], 'previous close')
        self.previous_pin = previous['desk_receipt']
        prev = json.loads(previous_request)
        q = deepcopy(self.template)
        need(prev['run_root'] == desk.CONTROL_ROOT + self.row['previous']
             and prev['split'] == q['split'] == 'dev' and prev['formal'] == q['formal']
             and prev['identities_sha256'] == q['identities_sha256']
             and prev['destination'] in {p + '/' + prior['step'] for p in desk.PARENTS.values()},
             'same seed gate')
        # Reuse the exact full-file references. The R3 consumer rechecks them in place.
        for name in ('a1', 'groups'):
            need(prev[name]['path'] == q[name]['path'], 'input path')
            q[name] = self.reference(prev[name])
        gate = self.reference(prev['unlocks'][desk.F])
        score = self.reference(score)
        need(gate['path'] != score['path'] and gate['sha256'] != score['sha256'], 'separate grants')
        # reconcile() does not export the grant pin. Its independent source is the
        # previous request identified by the signed close, never the owner's reply.
        need(prior.setdefault('gate_pin', gate['sha256']) == gate['sha256'], 'prior grant')
        q['unlocks'] = {desk.F: gate, 'scoring': score}
        q['receipts']['F3'] = self.prep.ref(prev['destination'] + '/F3.json', prior['copies']['f3'][0])

        mapped, _ = self.vol._bind(raw, keeper, estimate, proof, now_ns)
        self.primary = desk.decide(mapped, self.step)['primary']
        self.disks = deepcopy(raw['body'])
        self.volumes = self.volume._old_view(mapped['volumes'])
        self.keeper = deepcopy(keeper)
        backup, = set(desk.PARENTS) - {self.primary}
        self.targets = dict(destination=desk.PARENTS[self.primary] + '/' + self.step,
                            backup=desk.PARENTS[backup] + '/' + self.step,
                            log=keeper['station_log']['real'])
        q.update(self.targets)
        p = q['packing']
        settled = packing_gate.access_gate(p['path'], p['sha256'], q['formal']['sha256'],
                                           q['certificate']['sha256'], q['decision'])
        need(settled['status'] == 'settled' and settled['comparison'] == 'include', 'packing')
        self.settled = self.prep.enc(settled)
        q['receipts']['disposition']['sha256'] = self.prep.sha(self.settled)
        self.raw = self.prep.enc(q)
        need(not re.search(rb'@[A-Z0-9_]+@', self.raw), 'request slots')
        self.phase = 'request'
        return dict(request=self.raw, settled=self.settled)

    def compile(self, *, scope, reviewed_request_pin, owner_pin):
        """Freeze the original score call and the START-aware worker for independent review."""
        self._take('request')
        need, sha = self.io.need, self.prep.sha
        need(sha(self.raw) == reviewed_request_pin and self.desk.digest(owner_pin), 'request review')
        self.owner = owner_pin
        issue = scope['issue']
        need(set(scope) == {'step', 'seed', 'purpose', 'issue', 'lease'}
             and all(scope[k] == v for k, v in self.keeper['scope'].items())
             and re.fullmatch('[A-Za-z0-9_-]+', issue) and self.vol.admin.text(scope['lease']), 'issue')
        self.scope = deepcopy(scope)
        spec = dict(self.ext['spec_template'], issue=issue, request=reviewed_request_pin,
                    expected_runtime=self.runtime)
        spec_bytes = (json.dumps(spec, sort_keys=True, separators=(',', ':'), allow_nan=False)
                      + '\n').encode()
        # Preserve the original, verified call as the source of the score arguments.
        worker = self.ext['worker_template']
        modules = self.runtime['modules']
        roots = (spec['bundle'], str(PurePosixPath(modules['cl149_gate']['path']).parent),
                 str(PurePosixPath(modules['cl131']['path']).parents[1]))
        worker, count = re.subn(r'(?m)^export PYTHONPATH=\S+ ',
                                lambda _: 'export PYTHONPATH=' + quote(':'.join(roots)) + ' ', worker)
        need(count == 1 and modules['scoring_entries']['path'] == spec['bundle'] + '/scoring_entries.py'
             and self.runtime['python']['path'] + ' -B ' + modules['scoring_entries']['path']
             + ' score ' + self.vol.control + '/request.json @REQUEST_SHA@' in worker, 'score call')
        # Both formal and certificate assemblies pass through the same projection.
        # Bind the complete actual worker (including this reader) in every receipt.
        call = self.runtime['python']['path'] + ' -B '
        entry = modules['scoring_entries']['path'] + ' score ' + self.vol.control + '/request.json @REQUEST_SHA@'
        worker = worker.replace(call + entry, call + '-c ' + quote(SCORE_COLUMNS) + ' ' + entry)
        worker = (worker.replace('@ISSUE@', issue).replace('@SPEC_SHA@', sha(spec_bytes))
                  .replace('@REQUEST_SHA@', reviewed_request_pin).encode())
        self.launch = (self.ext['launch_template'].replace('@REQUEST_SHA@', reviewed_request_pin)
                       .replace('@WORKER_SHA@', sha(worker)).encode())
        self.files = {'request.json': self.raw, 'settled.json': self.settled,
                      'start.spec.json': spec_bytes, 'start_probe.py': self.probe, 'worker.sh': worker}
        q = json.loads(self.raw)
        self.binding = self.prep.enc(dict(
            scope=self.scope, original_row=self.row, previous_pin=self.previous_pin,
            owner_pin=self.owner, targets=self.targets, gate=q['unlocks'][self.desk.F],
            score=q['unlocks']['scoring'], f3=q['receipts']['F3'], disposition=q['receipts']['disposition'],
            files={n: sha(b) for n, b in self.files.items()}, launch=sha(self.launch)))
        self.six = self.io.pins(self.files, self.launch, self.binding)
        self.phase = 'compiled'
        return dict(controls=dict(self.files), bindings=self.binding, launch=self.launch, pins=dict(self.six))

    def issue(self, approved):
        """Only after independent approval. Delivery remains with the original issuer."""
        self._take('compiled')
        self.io.need(approved['scope'] == self.scope and approved['pins'] == self.six
                     and approved['owner_pin'] == self.owner and approved['targets'] == self.targets
                     and approved['runtime'] == self.runtime
                     and approved['recipient'] == self.vol.receiver.RECEIVER, 'score approval')
        self.approved = deepcopy(approved)
        self.phase = 'issued'
        return dict(control_root=self.vol.control, controls=dict(self.files),
                    launch=self.launch, bindings=self.binding)

    def handoff(self, *, readback, received, reviewed, environment, sample, checks,
                raw, keeper, estimate, proof, now_ns, current):
        """Return the same launch bytes only after real recipient readback and later-step review."""
        self._take('issued')
        need = self.io.need
        original = dict(launch=self.launch, bindings=self.binding,
                        **{k: self.files[name] for k, name in self.io.ROLES.items()})
        pins = self.io.read_six(original, readback, received['pins'])
        self.io.same(keeper, dict(self.keeper, scope=self.scope), 'same keeper')
        need(all(received[k] == self.approved[k] for k in
                 ('scope', 'pins', 'owner_pin', 'runtime', 'targets', 'recipient'))
             and checks['recipient'] == received['recipient'] and checks['scope'] == self.scope
             and reviewed['owner_pin'] == self.owner and reviewed['previous_pin'] == self.previous_pin
             and reviewed['parents'] == self.desk.PARENTS, 'same approval')
        need(raw['body'] == self.disks and sample['origin'] == raw['origin']
             and sample['scope'] == self.scope and sample['request'] == pins['request'],
             'same observation')
        actual = dict(scope=self.scope, origin=sample['origin'], request=pins['request'],
                      runtime=sample['runtime'], station_log=self.log_metadata(self.vol.admin, sample, keeper),
                      time_ns=self.disks['rounds'][-1]['at_ns'], control_dev=self.disks['control_dev'],
                      parents=self.volumes)
        part = self.vol.admin.project(self.row, reviewed, environment, keeper, actual)
        need(part['request'] == pins['request'] and part['expected_runtime'] == self.runtime
             and part['log'] == self.targets['log'] and part['volumes'] == self.volumes, 'actual handoff')
        state = {k: checks[k] for k in ('detached', 'external_witness', 'owner_scope', 'owner_checked',
                                       'all_dependencies_verified', 'pending', 'log_reconciled')}
        state.update({k: keeper[k] for k in ('exclusive', 'womd_clear', 'unused', 'in_flight')})
        q = json.loads(self.raw)
        roles = ('request', 'worker', 'launch')
        state.update(fresh=reviewed['fresh_at_handoff'], primary=self.primary, stat=current,
                     approved_final=tuple(self.six[k] for k in roles), readback=tuple(pins[k] for k in roles),
                     gate_pin=q['unlocks'][self.desk.F]['sha256'], current_pin=q['unlocks']['scoring']['sha256'],
                     prior_f3=(self.row['previous'], q['receipts']['F3']['sha256']))
        status = self.vol.review_later(raw, keeper, estimate, proof, now_ns, state, self.archive, self.refs)
        need(status == 'PC_REVIEW_ONLY', 'score review')
        self.phase = 'reviewed'
        return self.launch
