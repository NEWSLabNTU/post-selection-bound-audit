"""CL1294 review source. Functions for an authenticated bootstrap. No CLI, issuer or live site."""
from dataclasses import asdict, dataclass
import hashlib
import json
import os
import runpy
import re

QUOTA = 'AutoBot-nuPlan-heldout-multi-entry-2'
BASE = '第二次接标签，用于多对象分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'
EXTENDED = '第二次接标签，用于多对象分析及事后单次换入场景分组分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'


def need(ok):
    if not ok:
        raise RuntimeError('unbound or uncertain site state')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


@dataclass(frozen=True)
class Binding:
    # Values supplied out of band by site authorities, never reconstructed from EV, argv or the run.
    identity: str                  # issuer's unique evaluation identifier
    run: str                       # independently matched against launch admission
    pid: int                       # observed direct child, never the GPU forward grandchild
    birth: str                     # host boot id + original process start tick, retained after exit
    ev: str
    expected_json: bytes           # canonical expected outer RUN fields from release and bundle
    bundle: str
    disclosure: str                # A, C, or OFF (no grouping permission)
    plan_hash: str

    def fields(self):
        r = json.loads(self.expected_json)
        need(canonical(r) == self.expected_json and r['mode'] == 'real')
        need(type(self.pid) is int and self.pid > 0 and self.birth)
        need(self.disclosure in ('A', 'C', 'OFF'))
        need(r['run_root'] == os.path.join(r['run_dir'], 'root'))
        need(os.path.dirname(self.ev) == r['run_dir'] + '_launch')
        need(re.fullmatch(r'\d{8}T\d{6}', os.path.basename(self.ev)))
        for value in (self.identity, self.run, self.bundle, self.plan_hash,
                      r['parent_sha256'], r['evidence_program_sha256'], r['config_sha256'],
                      r['release_sha256'], r['shared_log_start_line_sha256']):
            need(type(value) is str and re.fullmatch('[0-9a-f]{64}', value))
        return r

    def fingerprint(self):
        return digest(canonical(dict(domain=QUOTA, evaluation=self.identity, run=self.run,
            launch=self.fields(), pid=self.pid, birth=self.birth, evidence=self.ev,
            bundle=self.bundle, disclosure=self.disclosure, plan=self.plan_hash)))

    def verify(self, identity, plan, caller_run):
        r = self.fields()
        need(identity == self.identity and caller_run == self.run == plan.run)
        need(self.plan_hash == digest(canonical(asdict(plan))))
        need(plan.host == '241' and plan.release == r['release_sha256'])
        need(plan.receipt == os.path.join(r['run_root'], 'WRITE_RECEIPT.json'))
        need(plan.purpose == (BASE if self.disclosure == 'OFF' else EXTENDED))
        return r


def argv_for(r):
    return ['--mode', 'real', '--config', r['config'], '--config-sha', r['config_sha256'],
            '--root', r['run_root'], '--release', r['release'], '--release-sha',
            r['release_sha256'], '--shared-line', r['shared_log_start_line_sha256']]


def enter_reader(runtime, argv):
    # The immutable site agent checks the entire import closure BEFORE loading even this module.
    # The independent observer binds the actual parked process, not the shell reporter's pid file.
    s, b = runtime.site, runtime.binding
    r = b.verify(s.identity, s.plan, runtime.caller_run)
    need(argv == argv_for(r) and b.pid == os.getpid())
    need(runtime.verify_process(b.pid, b.birth, b.fingerprint()) is True)
    need(runtime.verify_permissions(QUOTA, b, s.signatures) is True)
    need(runtime.verify_immutable_bundle(b.bundle, r) is True)
    need(s.binding == b and s.accounting.binding == b and s.disclosure == b.disclosure)
    need(s.owner_key.public_bytes_raw() != s.counter_key.public_bytes_raw())
    need(s.policy.attest_isolated_namespace(s.plan) is True)
    need(runtime.approved_source('ho_label.py', r['parent_sha256']) is True)
    import ho_label
    need(runtime.import_matches(ho_label, r['parent_sha256']) is True)
    return ho_label.main(argv, site=s, caller_run=runtime.caller_run)


def collect(runtime, argv):
    # Separate restricted identity. Receives only Ordinary and authenticated outer metadata.
    b, ns = runtime.binding, runtime.ordinary_namespace
    r = b.verify(runtime.evaluation_id, ns.plan, runtime.caller_run)
    need(runtime.verify_immutable_bundle(b.bundle, r) is True)
    need(runtime.observer_at_exit(b.pid, b.birth, b.fingerprint()) is True)
    need(argv and argv[0] in ('post', 'check') and argv[1] == b.ev)
    ns.allow(b.ev, r['run_dir'], ns.plan.receipt)
    path = runtime.bound_evidence_source(r['evidence_program_sha256'])
    need(runtime.parent_digest == r['parent_sha256'])
    exports = runpy.run_path(path, init_globals=dict(ordinary_namespace=ns, caller_run=b.run,
        verified_parent_sha=runtime.parent_digest,
        authenticated_run=r, authenticated_ev=b.ev, authenticated_pid=b.pid,
        authenticated_binding=b.fingerprint()))
    if argv[0] == 'post':
        need(len(argv) == 4 and argv[2] == r['run_dir'])
        need(runtime.check_original_exit(b, argv[3]) is True)
        return exports['post'](*argv[1:])
    need(len(argv) == 2)
    rc = exports['check'](b.ev)
    if rc:
        return rc
    # Technical evidence completeness is separate from scientific success and quota closure.
    # Preserve the independent accounting summary outside the run, including any uncertain state.
    need(runtime.reconcile_and_hold_if_incomplete(b, ns.plan.receipt) is True)
    return 0


if __name__ == '__main__':
    raise SystemExit('CL1294 is a review draft. No trusted site has been provisioned.')
