"""CL800 check: the real driver config differs from the rehearsal config (C21) exactly as dispatch r2 section 3 step 2
item 2 lists, and prints the key-by-key difference for the reviewer.  The allowed changes are written out here from
the dispatch text (independently of make_driver_real.py); stage0_expected_sha256 is recomputed from C19.
run(base, real, s0_sha) returns the failures.
usage: python -I -B check_driver_real.py T5_ROOT REAL_JSON"""
import hashlib
import json
import os
import sys

RV = '/home/thsxw/cl131/planted_signal_cl739/real_v13'
REF = '/home/thsxw/cl131/policy_real_cl231/runs/own'
# dispatch r2, section 3 step 2 item 2, one entry per listed change (None = key removed)
CHANGES = {
    'mode': 'real',
    'budgets': None,
    'rehearsal': None,
    'root': RV + '/run',
    'code_dir': RV + '/code',
    'matched': RV + '/code/inputs/development_v2_matched_recordings.csv',
    'stat_inference': RV + '/code/inputs/stat_inference.py',
    'feasibility_record': RV + '/code/inputs/FEASIBILITY_RECORD_MACHINE.md',
    'cost_levels_file': RV + '/code/inputs/cost/cost_levels_cl709_run1.txt',
    'cost_sets_file': RV + '/code/inputs/cost/cost_sets_cl730_run1.txt',
    'labels': '/home/thsxw/cl131/cl183_seed1/table_real',
    'unlock': RV + '/UNLOCK_CL739_PLANTED_v1.json',
    'addendum05': RV + '/code/inputs/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md',
    'freeze_record': RV + '/FREEZE_RECORD_v1_3_r3.md',
    'identity_reference': REF,
    'identity_reference_reports': {'P7': REF + '/report_P7.json', 'P8': REF + '/report_P8.json'},
}


def run(base, real, s0_sha):
    fails = []

    def chk(name, obs, exp):
        ok = obs == exp
        print('CHECK %s observed=%s expected=%s %s' % (name, json.dumps(obs, ensure_ascii=False),
                                                       json.dumps(exp, ensure_ascii=False), 'PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(name)

    exp = dict(base)
    for k, v in CHANGES.items():
        if v is None:
            exp.pop(k, None)
        else:
            exp[k] = v
    exp['stage0_expected_sha256'] = s0_sha
    for k in sorted(set(exp) | set(real)):
        chk('key %s' % k, real.get(k, '<absent>'), exp.get(k, '<absent>'))
    chk('budgets_absent', 'budgets' in real, False)
    chk('rehearsal_absent', 'rehearsal' in real, False)
    chk('parallel_kept_2', real.get('parallel'), 2)
    chk('delta_kept', real.get('delta'), '3.1852250056378315')
    return fails


def show_diff(base, real):
    print('--- key-by-key difference rehearsal (C21) -> real')
    for k in sorted(set(base) | set(real)):
        a, b = base.get(k, '<absent>'), real.get(k, '<absent>')
        if a != b:
            print('DIFF %s: %s -> %s' % (k, json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False)))
    print('UNCHANGED %s' % ', '.join(k for k in sorted(base) if k in real and base[k] == real[k]))


def load(T5):
    base = json.load(open(os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'remote', 'driver_rehearsal_r3.json'),
                          encoding='utf-8'))
    s0 = hashlib.sha256(open(os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'stage0_real_output', 'stage0.json'),
                             'rb').read()).hexdigest()
    return base, s0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    T5, rp = sys.argv[1:3]
    base, s0 = load(T5)
    real = json.load(open(rp, encoding='utf-8'))
    show_diff(base, real)
    fails = run(base, real, s0)
    print('SHA256 %s %s' % (hashlib.sha256(open(rp, 'rb').read()).hexdigest(), os.path.basename(rp)))
    print('RESULT=%s' % ('PASS' if not fails else 'FAIL'))
    sys.exit(1 if fails else 0)
