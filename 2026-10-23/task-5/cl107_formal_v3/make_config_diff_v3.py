# -*- coding: utf-8 -*-
"""CL107 part B: the formal entry config v2 and v3, each made by the unchanged job_formal.py run_config rule (read through the
existing cl99_formal/make_config_diff.py run_config_of) over its own runner's payload (cl99_formal/run_formal.py for v2,
run_formal_v3.py for v3), then diffed field by field; also the launch payload, the machine application and the runner
constants.  Every changed path must be one the CL107 ruling allows (ALLOWED below), else the check fails.  The roots table
itself (T8_ROOTS_FINAL -> T8_ROOTS_V3) is diffed apart: it is a new file under the ruling.
Frozen manifest / root record SHAs are made at the start from the file lists (a4 of the application): here both versions carry
the same marker, so they show no difference; formal_application.json is hashed for real.
Writes FORMAL_CONFIG_v3_DRAFT.json and CONFIG_DIFF_v2_TO_v3.json.  Local only.  usage: python -B make_config_diff_v3.py"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
CL99 = T5 / 'cl98_server_test_d0_tools' / 'cl99_formal'
sys.dont_write_bytecode = True
FROZEN_MARK = 'MADE_AT_START_FROM_THE_FILE_LISTS'

# The ruling (B.1 plus B.2 a): path patterns that may differ, each with its reason.
ALLOWED = (
    (r'^config\.train_roots\[\d+\]\.(h5_dir|train_data_path|artifact_sha256)$', 'B.1: new root from the equivalence table (待填 roots keep a placeholder)'),
    (r'^config\.load_num_workers$', 'B.1: workers 2 -> 4 (user 11-07 10:16)'),
    (r'^config\.(run_identity|output_dir|write_domain|controlled_stop\.control_path)$', 'B.1: new run identity and output paths'),
    (r'^config\.exp_name$', 'B.2 ruling: exp_name cl107-formal-v3-s20261006'),
    (r'^config\.(formal_run_application|frozen_h_manifest|frozen_root_record)\.path$', 'B.1: derived from the new deploy dir'),
    (r'^config\.formal_run_application\.sha256$', 'B.1: derived SHA of the changed application'),
    (r'^payload\.(deploy_dir|write_domain)$', 'B.1: new output paths'),
    (r'^payload\.decisions\.load_num_workers$', 'B.1: decisions.load_num_workers 2 -> 4'),
    (r'^payload\.runs\[0\]\.(id|control_path)$', 'B.1: run identity and its control path'),
    (r'^payload\.steps\[0\]\.id$', 'B.1: run identity'),
    (r'^payload\.common\.(load_num_workers|exp_name|write_domain)$', 'the same three as in the config'),
    (r'^application\.runs\[0\]\.(run_identity|output_dir|load_num_workers|controlled_stop\.control_path)$', 'B.1: run identity, paths, workers'),
    (r'^application\.decisions\.load_num_workers$', 'B.1: decisions.load_num_workers 2 -> 4'),
    (r'^runner\.(APPROVAL_LINE|EXPECTED_STDIN_SHA|RUN_ID|EXP_NAME|ROOTS_REL|ROOTS_SHA)$', 'run identity, roots table binding (B.2 a), derived stdin SHA'),
    (r'^runner\.PATHS\.(deploy_dir|write_domain)$', 'B.1: new output paths'),
    (r'^runner\.BINDINGS\[1\]\.(path|sha256)$', 'B.2 a: the roots table path and SHA'),
    (r'^runner\.DECISIONS\.load_num_workers$', 'B.1: decisions.load_num_workers 2 -> 4'),
    (r'^runner\.CONTROL_PATH$', 'derived from the run identity and deploy dir'),
)


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def flatten(value, prefix, out):
    if isinstance(value, dict) and value:
        for k in sorted(value):
            flatten(value[k], '%s.%s' % (prefix, k), out)
    elif isinstance(value, list) and value and any(isinstance(x, (dict, list)) for x in value):
        for i, x in enumerate(value):
            flatten(x, '%s[%d]' % (prefix, i), out)
    else:
        out[prefix] = value
    return out


def version(R, run_config_of, root=T5):
    """One version: its config doc, launch payload, machine application and runner constants, by that runner's own rules."""
    template = json.loads((root / R.TEMPLATE_REL).read_bytes())
    t1 = json.loads((root / R.T1R2 / 'files' / 't1_config.json').read_bytes())
    entries = json.loads((root / R.ENTRIES_REL).read_bytes())
    roots_doc = json.loads((root / R.ROOTS_REL).read_bytes())
    job_script = (root / R.TOOL_REL / 'job_formal.py').read_bytes()
    deploy = R.deploy_files(root / R.SRC_REL, job_script)
    payload = R.job_payload(R.PATHS, template, t1, entries, deploy, roots_doc['roots'], R.DECISIONS)
    app_bytes = R.json_bytes(R.application(R.PATHS, R.DECISIONS))
    frozen = {'formal_application.json': R.C.sha(app_bytes), 'frozen_h_manifest.jsonl': FROZEN_MARK, 'frozen_roots.json': FROZEN_MARK}
    doc = run_config_of(root / R.TOOL_REL / 'job_formal.py', payload, R.PATHS['deploy_dir'], R.PATHS['write_domain'])(dict(payload['runs'][0]), {'frozen_sha': frozen})
    runner = {'APPROVAL_LINE': R.APPROVAL_LINE, 'EXPECTED_STDIN_SHA': R.EXPECTED_STDIN_SHA, 'RUN_ID': R.RUN_ID, 'EXP_NAME': R.EXP_NAME, 'ROOTS_REL': R.ROOTS_REL,
              'ROOTS_SHA': R.ROOTS_SHA, 'PATHS': R.PATHS, 'CONTROL_PATH': R.CONTROL_PATH, 'BINDINGS': [{'path': x, 'sha256': y} for x, y in R.BINDINGS], 'DECISIONS': R.DECISIONS,
              'TOOL_REL': R.TOOL_REL, 'SRC_REL': R.SRC_REL, 'TEMPLATE_REL': R.TEMPLATE_REL, 'REV10_SHA': R.REV10_SHA, 'GPU_ENV': R.GPU_ENV, 'GPU_TARGET': R.GPU_TARGET,
              'RESERVATION': R.RESERVATION, 'SUB_RESERVES': R.SUB_RESERVES, 'CAPS': R.CAPS, 'STAGE': R.STAGE, 'RUN_MODE': R.RUN_MODE, 'PARENT': R.PARENT,
              'N_SAMPLES': R.N_SAMPLES, 'BATCH': R.BATCH, 'TARGET_EPOCHS': R.TARGET_EPOCHS, 'SSH_TIMEOUT_S': R.SSH_TIMEOUT_S,
              'WAIT': [R.POLL_S, R.WAIT_INTERVAL_S, R.WAIT_LIMIT_S, R.SAMPLE_S, R.SETTLE_S]}
    launch = {k: v for k, v in payload.items() if k not in ('template', 'roots')}
    launch['common'] = {k: v for k, v in payload['common'].items() if k != 'entry_code_sha256'}
    launch['entry_code_sha256'] = payload['common']['entry_code_sha256']
    return {'doc': doc, 'payload': launch, 'application': json.loads(app_bytes), 'application_sha256': R.C.sha(app_bytes), 'runner': runner, 'roots_doc': roots_doc,
            'job_payload_sha256': R.C.sha(R.json_bytes(payload))}


def flat_version(v):
    out = {}
    flatten({k: e['value'] for k, e in v['doc']['fields'].items()}, 'config', out)
    flatten(v['payload'], 'payload', out)
    flatten(v['application'], 'application', out)
    flatten(v['runner'], 'runner', out)
    return out


def reason_of(path):
    for pattern, why in ALLOWED:
        if re.match(pattern, path):
            return why
    return None


def diff(a, b):
    fa, fb = flat_version(a), flat_version(b)
    rows = []
    for k in sorted(set(fa) | set(fb)):
        if fa.get(k, '<absent>') != fb.get(k, '<absent>'):
            rows.append({'path': k, 'v2': fa.get(k, '<absent>'), 'v3': fb.get(k, '<absent>'), 'reason': reason_of(k)})
    same = sorted(k for k in set(fa) & set(fb) if fa[k] == fb[k])
    return rows, same


def outside_allowed(rows):
    """Test item 2: every changed path that the ruling does not allow."""
    return [r['path'] for r in rows if r['reason'] is None]


def roots_diff(old_doc, new_doc):
    rows = []
    for i, (o, n) in enumerate(zip(old_doc['roots'], new_doc['roots'])):
        for k in sorted(set(o) | set(n)):
            if k != 'v2' and o.get(k, '<absent>') != n.get(k, '<absent>'):
                rows.append({'root': i, 'root_id': o['root_id'], 'field': k, 'v2': o.get(k, '<absent>'), 'v3': n.get(k, '<absent>')})
    return rows


RULED_ROOT_FIELDS = {'h5_dir', 'train_data_path', 'artifact_sha256', 'file_list_sha256', 'acceptance_state', 'basis', 'basis_kind', 'content_sha_label', 'file_list_sha_label', 'repack',
                     'token', 'ledger_state'}  # token / ledger_state: the new root's evidence values, confirmed by the 2026-11-07 pair ruling


def load_both():
    mcd = module(CL99 / 'make_config_diff.py', 'cl99_make_config_diff')  # imports cl99 run_formal as F (v2), runs nothing else
    sys.path.insert(0, str(HERE))
    import run_formal_v3 as V  # noqa: E402
    return mcd, mcd.F, V


def main():
    mcd, F, V = load_both()
    v2, v3 = version(F, mcd.run_config_of), version(V, mcd.run_config_of)
    checks = {'v2_formal_application_sha256': v2['application_sha256'], 'v2_application_text_a4': '4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971',
              'v2_job_payload_sha256': v2['job_payload_sha256'], 'v2_job_payload_text_a4': '847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f'}
    checks['v2_reproduced'] = checks['v2_formal_application_sha256'] == checks['v2_application_text_a4'] and checks['v2_job_payload_sha256'] == checks['v2_job_payload_text_a4']
    rows, same = diff(v2, v3)
    bad = outside_allowed(rows)
    rroots = roots_diff(v2['roots_doc'], v3['roots_doc'])
    root_fields_outside = sorted({r['field'] for r in rroots if r['field'] not in RULED_ROOT_FIELDS})
    pending = [r['root_id'] for r in v3['roots_doc']['roots'] if r['artifact_sha256'].startswith('__')]
    out = {'schema': 'cl107-config-diff-v2-to-v3-v1', 'notice': 'made by each runner\'s own rule; v3 is a draft and not freezable while roots are 待填 or the addendum is unsigned',
           'reproduction_check': checks, 'differs': rows, 'outside_allowed': bad, 'same_count': len(same), 'same_paths': same,
           'v3_pending_roots': pending, 'v3_freezable': not pending and not v3['roots_doc'].get('signature_pending', True),
           'roots_table': {'v2': {'path': F.ROOTS_REL, 'sha256': F.ROOTS_SHA}, 'v3': {'path': V.ROOTS_REL, 'sha256': V.ROOTS_SHA}, 'differs': rroots,
                           'fields_outside_the_ruled_list': root_fields_outside,
                           'note': 'token and ledger_state follow the new root (remote_formal_start.py:238-241 checks them against the live ledger with the new h5_dir); confirmed by the 2026-11-07 pair ruling; acceptance_state COMMITTED for all 20 (run_t8.py:191 unchanged)'},
           'frozen_sha_note': 'frozen_h_manifest / frozen_root_record SHAs are generated at the start (a4); they will differ from v2 because rows carry the new artifact_sha256 and the record the new file_list SHAs and basis'}
    (HERE / 'FORMAL_CONFIG_v3_DRAFT.json').write_bytes((json.dumps(v3['doc'], ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8'))
    (HERE / 'CONFIG_DIFF_v2_TO_v3.json').write_bytes((json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8'))
    print(json.dumps({'differs': len(rows), 'outside_allowed': bad, 'same': len(same), 'v2_reproduced': checks['v2_reproduced'], 'roots_fields_outside': root_fields_outside, 'pending': len(pending)}, ensure_ascii=False))
    return 1 if bad or not checks['v2_reproduced'] else 0


if __name__ == '__main__':
    sys.exit(main())
