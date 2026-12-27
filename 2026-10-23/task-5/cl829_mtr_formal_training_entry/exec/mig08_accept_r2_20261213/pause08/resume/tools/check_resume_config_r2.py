"""supersedes check_resume_config.py: the ruling CL1104 must also be among the evidence.
R4 and R5 of CL1103: field by field, what a resumed attempt's documents change against the first attempt; reads only.
usage: python3 -I -S -B check_resume_config_r2.py PARENT_CONFIG RESUME_CONFIG
The allowed set is what a resume must change (CL1103 R5) and nothing else; every changed field is printed."""
import hashlib
import json
import sys
from pathlib import Path

FIELDS = {'run_identity', 'output_dir', 'controlled_stop', 'formal_run_application', 'parent_roots', 'verification_roots', 'approved_verification_rule_version', 'entry_code_sha256'}
MTR = {'restart', 'mount_status_path'}
ROW = {'run_identity', 'output_dir', 'controlled_stop'}
BASIS = '有证据的基础设施中断'
NEED = ('owner_approval', 'placement_record', 'stop_request', 'events', 'run_end_record', 'terminal', 'restart_basis_ruling')


def load(b):
    raw = Path(b['path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != b['sha256']:
        raise ValueError('digest differs: ' + b['path'])
    return json.loads(raw)


def diff(a, b):
    return sorted(k for k in set(a) | set(b) if (k in a) != (k in b) or a[k] != b[k])


def problems(old, new):
    bad, f, g = [], old['fields'], new['fields']
    top = diff({k: x for k, x in old.items() if k not in ('fields', 'mtr')}, {k: x for k, x in new.items() if k not in ('fields', 'mtr')})
    changed, mtr = diff(f, g), diff(old['mtr'], new['mtr'])
    print('FIELDS_CHANGED', changed)
    print('MTR_CHANGED', mtr)
    outside = top + sorted(set(changed) - FIELDS) + sorted(set(mtr) - MTR)
    if outside:
        bad.append('R5 a field outside the resume set changed: %s' % outside)
    if any(diff(f[k], g[k]) not in ([], ['value']) for k in set(f) & set(g)):
        bad.append('R5 something beside a value changed')
    code = diff(f['entry_code_sha256']['value'], g['entry_code_sha256']['value'])
    print('ENTRY_FILES_CHANGED', code)
    if code not in ([], ['mtr_runtime.py']):
        bad.append('R5 entry files changed: %s' % code)
    app0, app1 = load(f['formal_run_application']['value']), load(g['formal_run_application']['value'])
    rows = diff(app0['runs'][0], app1['runs'][0])
    print('APPLICATION_ROW_CHANGED', rows)
    if diff(app0, app1) != ['runs'] or len(app0['runs']) != 1 or len(app1['runs']) != 1 or not set(rows) <= ROW:
        bad.append('R5 the application changed beyond the attempt')
    restart = load(new['mtr']['restart'])
    reg0, reg1 = load(old['mtr']['registration']), load(restart['evidence']['attempt_registration'])
    print('REGISTRATION_CHANGED', diff(reg0, reg1), reg1['attempt_ids'])
    if diff(reg0, reg1) != ['attempt_ids'] or reg1['attempt_ids'] != reg0['attempt_ids'] + [g['run_identity']['value']]:
        bad.append('R5 the registration does more than append this attempt')
    stop = restart['evidence'].get('stop') or {}
    if restart['basis'] != BASIS or restart['basis'] not in reg0['approved_restart_bases']:
        bad.append('R4 basis: %r' % restart['basis'])
    if restart['training_curve_used'] is not False:
        bad.append('R4 training_curve_used: %r' % restart['training_curve_used'])
    absent = [n for n in NEED if len((stop.get(n) or {}).get('sha256', '')) != 64]
    if absent or (stop.get('accepted_by_the_training') or {}).get('effective') is not True:
        bad.append('R4 evidence absent: %s' % (absent or ['accepted_by_the_training']))
    print('RESTART', json.dumps({'basis': restart['basis'], 'cause': restart['evidence'].get('cause'), 'training_curve_used': restart['training_curve_used'],
                                 'evidence_digests': {n: stop[n]['sha256'] for n in NEED if n in stop}, 'owner_words': stop.get('owner_words')}, ensure_ascii=False, sort_keys=True))
    return bad


if __name__ == '__main__':
    found = problems(*[json.loads(Path(p).read_bytes()) for p in sys.argv[1:3]])
    for b in found:
        print('  ' + b)
    print('RESUME_CONFIG', 'PASS' if not found else 'FAIL')
    sys.exit(bool(found))
