"""supersedes test_check_resume_config.py: tests check_resume_config_r2.py, one more case.
R4 and R5 of CL1103: can check_resume_config.py fail?  Runs on Windows; no Linux, no server.
Input: the real seed-08 configuration, registration and application.  The resume documents here are written by this test in the form derive_resume.py gives
them (its 'write' calls); that derive_resume.py itself produces such documents is NOT shown here, the full rehearsal has to show it.
Each faulty case changes one thing; the check must refuse it with exactly one line of the named rule.  usage: python -B test_check_resume_config_r2.py NEW_DIR"""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
EXEC = HERE.parents[4]
CFG, TOOL = EXEC / 'nuplan_mig08_acceptance_20261206/configs/r2', HERE.parent / 'check_resume_config_r2.py'
FACTS = json.loads((EXEC / 'mtr0708_autoresume_20261212/facts/FACTS_S08.json').read_bytes())
ID = 'cl829-mtr-nuplan-s20261008'
read = lambda p: json.loads(Path(p).read_bytes())


def dump(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((json.dumps(v, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode())
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def main():
    work = Path(sys.argv[1]).resolve()
    work.mkdir()
    parent, reg, app = read(CFG / 'MTR_NUPLAN_S20261008_CANDIDATE.json'), read(CFG / 'registration_s08.json'), read(CFG / 'application_s08_a0001.json')
    parent['mtr']['registration'], parent['fields']['formal_run_application']['value'] = dump(work / 'reg0.json', reg), dump(work / 'app0.json', app)
    parent_path = dump(work / 'parent.json', parent)['path']
    digests = {n: {'path': n, 'sha256': '1' * 64} for n in ('owner_approval', 'placement_record', 'stop_request', 'events', 'run_end_record', 'terminal', 'restart_basis_ruling')}
    restart = {'identity': ID, 'attempt_id': ID + '-a0002', 'basis': '有证据的基础设施中断', 'training_curve_used': False,
               'evidence': {'cause': 'controlled_stop_requested_by_owner', 'stop': dict(digests, accepted_by_the_training={'effective': True})}}
    new = copy.deepcopy(parent)
    v = new['fields']
    row = {'run_identity': ID + '-a0002', 'output_dir': FACTS['runs'] + '/' + ID + '-a0002', 'controlled_stop': {'control_path': FACTS['control'] + '/resume_a0002/controlled_stop.json'}}
    for k, x in row.items():
        v[k]['value'] = x
    v['parent_roots']['value'], v['verification_roots']['value'] = [{'root_id': ID + '-a0001', 'path': FACTS['runs'] + '/' + ID + '-a0001', 'lineage_sha256': '2' * 64}], []
    v['approved_verification_rule_version']['value'], v['entry_code_sha256']['value'] = 'cl94-crossroot-v1', dict(FACTS['entry_resume_sha256'])
    new['mtr']['mount_status_path'] = FACTS['control'] + '/resume_a0002/mount_lost.json'
    app1, reg1 = copy.deepcopy(app), dict(reg, attempt_ids=reg['attempt_ids'] + [ID + '-a0002'])
    app1['runs'][0].update(row)
    ok = []

    def case(name, rule, change):
        c, s, g, a = (copy.deepcopy(x) for x in (new, restart, reg1, app1))
        change(c, s, g, a)
        d = work / name
        s['evidence']['attempt_registration'] = dump(d / 'registration.json', g)
        c['mtr']['restart'], c['fields']['formal_run_application']['value'] = dump(d / 'restart.json', s), dump(d / 'application.json', a)
        r = subprocess.run([sys.executable, '-B', str(TOOL), parent_path, dump(d / 'config.json', c)['path']], capture_output=True, env={'PYTHONIOENCODING': 'utf-8', 'SYSTEMROOT': 'C:\\Windows'})
        out = r.stdout.decode('utf-8').splitlines()
        tail = [x.strip() for x in out if x.startswith('  ')]
        good = (r.returncode == 0 and out[-1:] == ['RESUME_CONFIG PASS']) if rule is None else (r.returncode == 1 and len(tail) == 1 and tail[0].startswith(rule) and out[-1:] == ['RESUME_CONFIG FAIL'])
        if rule is None:
            print('\n'.join(out))
        print('%s  %-30s %s' % ('PASS' if good else 'FAIL', name, tail or (r.stderr.decode('utf-8', 'replace')[-300:] if r.returncode else 'accepted')))
        ok.append(good)

    case('unchanged', None, lambda c, s, g, a: None)
    case('R5_learning_rate', 'R5', lambda c, s, g, a: c['fields']['learning_rate'].update(value=0.0002))
    case('R5_mig_device', 'R5', lambda c, s, g, a: c['fields']['required_process_env']['value'].update(CUDA_VISIBLE_DEVICES='0'))
    case('R5_order_file', 'R5', lambda c, s, g, a: c['mtr']['order'].update(sha256='0' * 64))
    case('R5_second_entry_file', 'R5', lambda c, s, g, a: c['fields']['entry_code_sha256']['value'].update({'train_entry.py': '0' * 64}))
    case('R5_application_extra', 'R5', lambda c, s, g, a: a['runs'][0].update(added_by_test=1))
    case('R5_registration_seed', 'R5', lambda c, s, g, a: g.update(seed=1))
    case('R5_registration_two_attempts', 'R5', lambda c, s, g, a: g['attempt_ids'].append('another'))
    case('R4_basis_not_registered', 'R4', lambda c, s, g, a: s.update(basis='planned_smoke_boundary'))
    case('R4_training_curve_used', 'R4', lambda c, s, g, a: s.update(training_curve_used=True))
    case('R4_no_approval_record', 'R4', lambda c, s, g, a: s['evidence']['stop'].pop('owner_approval'))
    case('R4_no_ruling', 'R4', lambda c, s, g, a: s['evidence']['stop'].pop('restart_basis_ruling'))
    case('R4_no_evidence', 'R4', lambda c, s, g, a: s['evidence'].update(stop={}))
    print('RESULT: %s (%d rows)' % ('PASS' if all(ok) else 'FAIL', len(ok)))
    return not all(ok)


if __name__ == '__main__':
    sys.exit(main())
