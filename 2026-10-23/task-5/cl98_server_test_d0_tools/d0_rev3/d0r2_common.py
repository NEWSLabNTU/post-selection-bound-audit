"""CL v0.98 D0 revision (note 4bfd924d... part two and three): the binding comes from the live status and the process, code and config readings; the database baseline comes only after the stop.  Uses ../d0 as it is: d0_common.py, remote_lib_d0.py and run_d0_preflight.py are not changed.
No runner is to be called with --confirmed before its own approval.  The preflight is not run again; step 2 reads everything again on the server before anything is sent."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CL98 = HERE.parent
sys.path.insert(0, str(CL98 / 'd0'))
import d0_common as OLD  # noqa: E402
import run_d0_preflight as PRE  # noqa: E402

C = OLD.C
SCHEMA = 'cl98-d0-execute-binding-v2'
EVIDENCE = CL98 / 'd0' / 'evidence' / 'd0_preflight' / 'attempt_01'
STDOUT_SHA = '8cb34777b45a7ba1010c9afcf9cd8c8be316cd1e42f5334246babadb59ccf44c'
JUDGEMENT_SHA = '57cbfa86a10ac8148fc1c062bf4aae2e4f0fc0f3535469339533259cea6cb863'
VOID_BINDING_SHA = '3b9de3d03d39188a706c4345e4ad87a92ddbca0936bdeb18930d6645a122aec1'
REPORT_SHA = '41a1d1169876b41a66696f1dc7db9c96c7e72e2b91949818f3604c07e9d82f0a'
BINDINGS = PRE.bindings() + (
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_T1R2_D0rev.md', '4bfd924dfffad5da5dfdce54394fe43caa4b36740508993aa2736edf4ecfc042'),
    ('cl98_server_test_d0_tools/APPROVAL_NOTE_CL_v0_98_entries_D0fix_Tpack.md', '5d0f2669138b0b6d016f7fe8dee3ff3e612c068da46e2575e230de0f5390d18c'),
    ('cl98_server_test_d0_tools/d0_rev2/DELIVERY_MANIFEST_D0R2.sha256', '021d771db4413400697cb2fdbebf4dfd1010d15173e161c20d98065ccd9623ac'),
    ('cl98_server_test_d0_tools/d0/D0_PREFLIGHT_REPORT_CL_v0_98.md', REPORT_SHA),
    ('cl98_server_test_d0_tools/d0/evidence/d0_preflight/attempt_01/stdout.jsonl', STDOUT_SHA),
    ('cl98_server_test_d0_tools/d0/evidence/d0_preflight/attempt_01/D0_PREFLIGHT_JUDGEMENT.json', JUDGEMENT_SHA),
    ('cl98_server_test_d0_tools/d0/evidence/d0_preflight/attempt_01/D0_EXECUTE_BINDING.json', VOID_BINDING_SHA))
STATUS_FIELDS = ('schema', 'stages', 'inflight_unwritten_bytes', 'reserve_free_bytes', 'state_counts', 'reservation_rows', 'active_rows', 'held_rows', 'reservations_sha256')
DAEMON_FIELDS = ('pid', 'start_ticks', 'uids', 'argv', 'cwd', 'exe', 'cgroup')
MASK_FIELDS = ('SigIgn', 'SigCgt', 'SigBlk', 'interrupt_ignored', 'interrupt_caught', 'interrupt_blocked')
SOCKET_FIELDS = ('kind', 'ino', 'mode')
HELD_FIELDS = ('token', 'task_id', 'stage', 'component', 'output_root', 'reserved_bytes', 'actual_written_bytes', 'state')
REQUIRED_TRUE = ('nvidia_smi_first', 'account_and_host', 'boot_id_read', 'exactly_one_daemon', 'daemon_identity_complete', 'daemon_uids_this_account', 'daemon_acts_on_interrupt', 'daemon_holds_the_named_database', 'config_read', 'config_names_the_paths', 'socket_present', 'status_read',
                 'no_active_reservation', 'code_directory_flat_and_read', 'ledger_file_is_the_bound_one', 'daemon_script_is_in_the_named_directory', 'daemon_config_argument_is_the_named_one', 'scan_rules', 'no_h5_scope')
GAP_CRITERION = 'no_other_process_refers_to_the_ledger_directory'
STATUS_SCOPE = ('covers only what status returns: the schema, stage summaries, in-flight and reserve figures, and reservation rows of token, task_id, stage, component, output_root, reserved_bytes, actual_written_bytes and state; '
                'it is not a database snapshot: metadata, events and artifact rows are not in it, and the database baseline is taken after the stop')
READ_AGAIN = 'a candidate from one earlier reading; step 2 reads all of it again on the server before anything is sent, and stops on any difference; nothing here approves a stop, a migration or a restart'
EXECUTE_ALLOWED = OLD.EXECUTE_ALLOWED
EXECUTE_COUNTS = OLD.EXECUTE_COUNTS
EXECUTE_SSH_S = OLD.EXECUTE_SSH_S


class BindingRefused(ValueError):
    pass


class Joined:
    """The stdin script: the unchanged library + this gate, as one file for runner_common_cl98."""

    def __init__(self, name):
        self.name = name

    def read_bytes(self):
        return (OLD.D0 / 'remote_lib_d0.py').read_bytes() + (HERE / self.name).read_bytes()


def identity_of(raw):
    """What cross_stage_ledger._config_identity computes, from the config text.  Step 2 has the real code load the real file and stops if it differs, before anything is sent; the database value is compared only after the stop."""
    legacy = [dict(r, stage=str(r['stage']), actual_allocated_bytes=int(r['actual_allocated_bytes'])) for r in raw.get('legacy_committed', [])]
    budgets = {k: {'cap_bytes': int(v['cap_bytes']), 'fixed_overhead_bytes': int(v['fixed_overhead_bytes'])} for k, v in sorted(raw['budgets'].items())}
    return OLD.canonical({'project_root': raw['project_root'], 'reserve_free_bytes': int(raw['reserve_free_bytes']), 'budgets': budgets, 'legacy_committed': legacy})


def need(row, fields, label):
    missing = [f for f in fields if not isinstance(row, dict) or f not in row or row[f] is None]
    if missing:
        raise BindingRefused('%s: fields missing: %s' % (label, missing))
    return {f: row[f] for f in fields}


def make_binding(rows, judgement, basis):
    """The candidate from what was already retrieved.  It reads nothing of the snapshot row: an immutable view with side data says nothing authoritative about the database.  Any missing field or failed criterion refuses; nothing is filled in."""
    crit = judgement.get('criteria') or {}
    bad = [k for k in REQUIRED_TRUE if (crit.get(k) or {}).get('ok') is not True] + [k for k in crit if k.startswith('new_path_absent_') and crit[k].get('ok') is not True]
    if not any(k.startswith('new_path_absent_') for k in crit):
        bad.append('new_path_absent_*')
    if bad:
        raise BindingRefused('criteria do not hold: %s' % sorted(bad))
    original = judgement.get('tool_original') or {}
    unknown = list(original.get('unknown') or [])
    if original.get('false') and set(original['false']) - {k for k in original['false'] if k.startswith(('snapshot_', 'stage_not_yet', 'database_under'))}:
        raise BindingRefused('criteria are false: %s' % original['false'])
    gap = judgement.get('own_session_sshd_gap')
    if set(unknown) - {GAP_CRITERION} - {k for k in unknown if k.startswith(('snapshot_', 'stage_not_yet', 'database_under'))}:
        raise BindingRefused('unknown criteria remain: %s' % unknown)
    if GAP_CRITERION in unknown and (not gap or gap.get('accepted') is not True):
        raise BindingRefused('the unknown client scan is not the structural own-session gap')
    if (crit.get(GAP_CRITERION) or {}).get('ok') is False:
        raise BindingRefused('another process refers to the ledger directory')
    daemon = need(C.one(rows, 'daemon', 'identity'), DAEMON_FIELDS, 'daemon')
    masks = need(C.one(rows, 'daemon', 'signal_masks'), MASK_FIELDS, 'signal masks')
    if masks['interrupt_ignored'] or masks['interrupt_blocked'] or not masks['interrupt_caught']:
        raise BindingRefused('the daemon would not act on the interrupt')
    socket_row = need(C.one(rows, 'status', 'socket'), SOCKET_FIELDS, 'socket')
    if socket_row['kind'] != 'socket':
        raise BindingRefused('the endpoint is not a socket')
    boot = C.one(rows, 'identity_time', 'boot_id').get('text')
    if not boot:
        raise BindingRefused('boot id missing')
    status = C.one(rows, 'status', 'status')
    if status.get('state') != 'present':
        raise BindingRefused('status was not read')
    bound_status = {f: status.get(f) for f in STATUS_FIELDS}
    need(status, STATUS_FIELDS, 'status')
    if bound_status['schema'] != 'cross-stage-ledger-status-v1':
        raise BindingRefused('another status schema: %s' % bound_status['schema'])
    if bound_status['active_rows'] != []:
        raise BindingRefused('ACTIVE reservations exist')
    for held in bound_status['held_rows']:
        need(held, HELD_FIELDS, 'HELD row')
    if OLD.STAGE in bound_status['stages']:
        raise BindingRefused('the stage is already in status')
    for name, usage in bound_status['stages'].items():
        need(usage, ('cap_bytes', 'fixed_overhead_bytes', 'committed_bytes', 'reserved_bytes'), 'stage %s' % name)
    if sum(bound_status['state_counts'].values()) != bound_status['reservation_rows']:
        raise BindingRefused('state counts do not add up to the reservation rows')
    config_row = C.one(rows, 'config', 'file')
    config_bytes = OLD.join_parts(rows, 'config_content').get('config')
    if config_bytes is None or C.sha(config_bytes) != config_row.get('sha256'):
        raise BindingRefused('the config content was not retrieved whole')
    code_rows = [r for r in rows if r.get('section') == 'code' and r.get('item') == 'file']
    contents = OLD.join_parts(rows, 'code_content')
    code_files = {}
    for row in code_rows:
        if row.get('kind') != 'file' or row.get('complete') is not True or not row.get('sha256'):
            raise BindingRefused('code file %s was not read whole' % row.get('name'))
        if row['name'] not in contents or C.sha(contents[row['name']]) != row['sha256']:
            raise BindingRefused('code file %s content differs from its row' % row['name'])
        code_files[row['name']] = row['sha256']
    if not code_files or sorted(code_files) != sorted(C.one(rows, 'code', 'listing').get('names') or []):
        raise BindingRefused('the code listing and its rows differ')
    old_identity = identity_of(json.loads(config_bytes.decode('utf-8')))
    new_bytes, new_identity = OLD.planned_config(config_bytes, old_identity)
    stale = [{'pid': gap['identity']['pid'], 'start_ticks': gap['identity']['start_ticks']}] if gap and gap.get('identity') else []
    return {'schema': SCHEMA, 'boot_id': boot, 'daemon': daemon, 'signal_masks': masks, 'socket': socket_row, 'config_sha256': C.sha(config_bytes), 'code_files': code_files, 'old_config_json': old_identity, 'new_config_json': new_identity,
            'new_config_b64': base64.b64encode(new_bytes).decode('ascii'), 'new_config_sha256': C.sha(new_bytes), 'status': bound_status, 'status_scope': STATUS_SCOPE, 'read_again': READ_AGAIN, 'preflight_payload_sha256': C.one(rows, 'identity_time', 'identity').get('payload_sha256'),
            'stale_own_session_identities': stale, 'original_unknowns': unknown, 'basis': dict(basis)}


def execute_payload(root, binding, script_sha, paths=None, new_paths=None, g2=None, account=C.ACCOUNT, hostname=C.HOSTNAME):
    if binding.get('schema') != SCHEMA:
        raise ValueError('not a v2 binding: %s' % binding.get('schema'))
    payload = OLD.execute_payload(root, binding, script_sha, paths, new_paths, g2, account, hostname)
    payload['stale_identities'] = [OLD.G2_ACCEPTED_IDENTITY] + list(binding['stale_own_session_identities'])
    payload['status_fields'] = list(STATUS_FIELDS)
    payload['reservation_fields'] = list(HELD_FIELDS)
    return payload


def judge_execute(rows, payload, result, ev, adir):
    verdict, code = OLD.judge_execute(rows, payload, result, ev, adir)
    verdict['gate'] = 'd0r2_execute'
    verdict['after_stop'] = C.one(rows, 'after_stop')
    scans = [r for r in rows if r.get('section', '').startswith('process_scan_')]
    verdict['own_session_sshd'] = [{'label': r['section'], 'tool_original': r.get('driver_rule'), 'structural_rule_accepted': r.get('structural_rule_accepted'), 'gap': r.get('own_session_sshd_gap')} for r in scans]
    verdict['risk_acceptance'] = 'the original unknown stays unknown; the structural own-session rule is a risk acceptance for that gap alone (note 4bfd924d... part three), and covers nothing about the daemon, the database or any signal'
    return verdict, code
