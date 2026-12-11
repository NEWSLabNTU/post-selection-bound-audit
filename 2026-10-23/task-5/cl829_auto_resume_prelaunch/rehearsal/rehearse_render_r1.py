"""CL829 auto-resume rehearsal, part 1: the supervisor's rendering against the manual recovery files (no host access).

usage: python -I -S -B rehearse_render_r1.py --build BUILD_ROOT --out NEW_DIR
The supervisor is taken from BUILD_ROOT/deploy/deploy_auto_resume_r1.sh (the deployment payload) and must equal
code/auto_resume_s06.py. Prints one CASE line per case and a final RESULT line; writes NEW_DIR/RENDER_RESULTS.json.
"""
import argparse
import ast
import base64
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
T5 = PKG.parent
H = T5 / 'cl829_mtr_formal_training_entry/exec/handoff_20261206'
PS = 'ps -o pid,etime,ni,rss,args -u thsxw'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def drop_ps(text):
    return '\n'.join(l for l in text.split('\n') if not l.startswith(PS))


def files_of(k):
    d = H / ('recovery%d' % k)
    out = {'prepare': 'prepare_resume%d.py' % k, 'driver': 'run_three_seeds_nas.py', 'stage': 'stage_and_prepare%d.sh' % k,
           'launch': 'launch_resume%d.sh' % k, 'verify': 'verify_progress%d.sh' % k, 'read_current': 'read_current.sh',
           'launch_verify': 'launch_verify%d.sh' % k}
    return dict((kind, (d / name).read_text(encoding='utf-8')) for kind, name in out.items() if (d / name).is_file())


def a0009_from_make_recovery11(a0010):
    """Facts of a0009 as the manual tool make_recovery11.py used them (its mapping keys), matched by role."""
    tree = ast.parse((H / 'make_recovery11.py').read_text(encoding='utf-8'))
    node, = [n.value for n in ast.walk(tree) if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == 'mapping']
    facts = {'attempt': 9}
    for key, value in zip(node.keys, node.values):
        key = key.value
        consts = [c.value for c in ast.walk(value) if isinstance(c, ast.Constant) and isinstance(c.value, str)]
        if isinstance(value, ast.Constant):
            if value.value == a0010['run_id']:
                facts['run_id'] = key
            elif value.value == a0010['checkpoint_sha256']:
                facts['checkpoint_sha256'] = key
            elif value.value == str(a0010['global_step']):
                facts['global_step'] = int(key)
            elif re.fullmatch(r'==\d+', key):
                facts['completed_epochs'] = int(key[2:])
        elif any(c.endswith('MTR_WOMD_S20261006_NAS.json') for c in consts):
            facts['config_sha256'] = key
        elif any(c.endswith('TARGET_NAS_PARSE_RECEIPT.json') for c in consts):
            facts['receipt_sha256'] = key
    assert sorted(facts) == ['attempt', 'checkpoint_sha256', 'completed_epochs', 'config_sha256', 'global_step', 'receipt_sha256', 'run_id'], facts
    return facts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--build', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    build, out = Path(a.build), Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    deploy = (build / 'deploy/deploy_auto_resume_r1.sh').read_text(encoding='utf-8')
    files = ast.literal_eval([l for l in deploy.split('\n') if l.startswith('files=')][0][len('files='):])
    src = base64.b64decode(files['auto_resume_s06.py'])
    code_sha = sha((PKG / 'code/auto_resume_s06.py').read_bytes())
    ns = {'__name__': 'auto_resume_s06_rehearsal'}
    exec(compile(src, 'auto_resume_s06.py', 'exec'), ns)
    Stop = ns['Stop']
    init_prod = json.loads((build / 'out/INIT_production_a0012.json').read_bytes())
    init_dry = json.loads((build / 'out/INIT_dryrun_a0011.json').read_bytes())
    ref = init_prod['reference_changed_lines']
    f10, f11, f12 = files_of(10), files_of(11), files_of(12)
    results = {'python': sys.version.split()[0], 'supervisor_payload_sha256': sha(src), 'code_sha256': code_sha,
               'payload_equals_code': sha(src) == code_sha, 'cases': []}
    bad = []

    def case(name, expect, ok, **detail):
        passed = bool(ok)
        results['cases'].append(dict(name=name, expect=expect, passed=passed, **detail))
        print('CASE %s %s %s' % (name, 'PASS' if passed else 'FAIL', json.dumps(detail, sort_keys=True, default=str)[:600]))
        if not passed:
            bad.append(name)

    def stop_of(fn):
        try:
            fn()
        except Stop as stop:
            return stop.reason
        return None

    case('payload_equals_code', 'payload sha == code/auto_resume_s06.py sha', results['payload_equals_code'])

    # ---------------- R1: a0011 -> a0012, the transition done by hand at 00:07-00:09
    a0010, a0011 = init_dry['previous_failure'], init_prod['previous_failure']
    cur11 = init_dry['current']
    t11 = dict((k, f11[k]) for k in ns['TEMPLATE_KINDS'])
    C12 = sha((H / 'recovery12/observed/6181/MTR_WOMD_S20261006_NAS.json').read_bytes())
    R12 = sha((H / 'recovery12/observed/6181/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
    D12 = sha(f12['driver'].encode())
    first = ns['render_first'](11, a0010, a0011, cur11, t11, ref)
    second = ns['render_second'](11, a0010, a0011, cur11, t11, ref, R12, D12, C12)
    eq = dict((k, first[k] == f12[k]) for k in ('prepare', 'driver', 'read_current'))
    eq['stage_minus_ps_line'] = drop_ps(first['stage']) == f12['stage']
    eq['stage_raw'] = first['stage'] == f12['stage']
    for k in ('launch', 'verify', 'launch_verify'):
        eq[k] = second[k] == f12[k]
    case('R1_render_11_to_12_equals_manual', 'prepare/driver/read_current/launch/verify/launch_verify byte-equal; stage equal after the ps line',
         all(v for k, v in eq.items() if k != 'stage_raw'), equal=eq)

    # ---------------- R2: a0010 -> a0011, the transition done by hand at 21:33 on 12-06
    a0009 = a0009_from_make_recovery11(a0010)
    cur10 = {'attempt': 10, 'config_sha256': a0010['config_sha256'], 'receipt_sha256': a0010['receipt_sha256'],
             'driver_sha256': sha(f10['driver'].encode()), 'ordinal_index': 2}
    t10 = dict((k, f10[k]) for k in ns['TEMPLATE_KINDS'])
    C11, R11, D11 = cur11['config_sha256'], cur11['receipt_sha256'], cur11['driver_sha256']
    first10 = ns['render_first'](10, a0009, a0010, cur10, t10, ref)
    second10 = ns['render_second'](10, a0009, a0010, cur10, t10, ref, R11, D11, C11)
    eq10 = dict((k, first10[k] == f11[k]) for k in ('prepare', 'driver', 'read_current'))
    eq10['stage_ps_lines_dropped_both'] = drop_ps(first10['stage']) == drop_ps(f11['stage'])
    eq10['stage_raw'] = first10['stage'] == f11['stage']
    for k in ('launch', 'verify', 'launch_verify'):
        eq10[k] = second10[k] == f11[k]
    diffs10 = {}
    for k in ('prepare', 'launch', 'verify', 'launch_verify'):
        got = first10.get(k, second10.get(k))
        if got != f11[k]:
            diffs10[k] = list(difflib.unified_diff(f11[k].split('\n'), got.split('\n'), lineterm='', n=0))[:10]
    case('R2_render_10_to_11_equals_manual', 'same as R1 for the earlier transition (ps line added by hand in a0011 stage)',
         all(v for k, v in eq10.items() if k != 'stage_raw'), equal=eq10, a0009=a0009, diffs=diffs10)

    # ---------------- R3: a0012 -> a0013 forward, synthetic a0012 failure at epoch 33
    cur12 = init_prod['current']
    t12 = dict((k, f12[k]) for k in ns['TEMPLATE_KINDS'])
    fac12 = {'attempt': 12, 'run_id': sha(b'rehearsal synthetic a0012 run')[:32], 'completed_epochs': 33,
             'global_step': 51327 + 6 * 1901, 'checkpoint_sha256': sha(b'rehearsal synthetic a0012 epoch 33'),
             'config_sha256': cur12['config_sha256'], 'receipt_sha256': cur12['receipt_sha256'], 'driver_sha256': cur12['driver_sha256']}
    R13, C13 = sha(b'rehearsal synthetic receipt 13'), sha(b'rehearsal synthetic config 13')
    r3_stop = None
    try:
        first13 = ns['render_first'](12, a0011, fac12, cur12, t12, ref)
        D13 = sha(first13['driver'].encode())
        second13 = ns['render_second'](12, a0011, fac12, cur12, t12, ref, R13, D13, C13)
    except Stop as stop:
        r3_stop = [stop.reason, stop.details]
        first13, second13, D13 = {}, {}, None
    leftovers = {}
    if not r3_stop:
        rendered = dict(first13, **second13)
        names = {'prepare': 'prepare_resume13.py', 'driver': 'run_three_seeds_nas.py', 'stage': 'stage_and_prepare13.sh',
                 'read_current': 'read_current.sh', 'launch': 'launch_resume13.sh', 'verify': 'verify_progress13.sh',
                 'launch_verify': 'launch_verify13.sh'}
        (out / 'forward_a0013').mkdir()
        for kind, name in names.items():
            with open(str(out / 'forward_a0013' / name), 'xb') as h:
                h.write(rendered[kind].encode())
        with open(str(out / 'forward_a0013/PREPARE_DIFF_12_13.txt'), 'xb') as h:
            h.write(''.join(difflib.unified_diff(f12['prepare'].splitlines(True), first13['prepare'].splitlines(True),
                                                 fromfile='prepare_resume12.py', tofile='prepare_resume13.py')).encode())
        must_absent = {
            'prepare': ['a0011', 'recovery11', 'fr11', a0011['run_id'], a0011['checkpoint_sha256'], a0011['config_sha256'],
                        a0011['receipt_sha256'], '51327', 'epoch=028', 'Fifth', '==27', "'epoch':27"],
            'driver': ['recovery12', 'fr12'], 'read_current': ['fr12', 'a0012'],
            'stage': ['recovery11', 'fr11', 'prepare_resume12', 'CL829_PREP12'],
            'launch': ['fr11', 'recovery11', 'Fifth', 'epoch27', cur12['receipt_sha256'], cur12['driver_sha256']],
            'verify': ['fr12', 'a0012', 'recovery11', cur12['config_sha256'], '51327', '==28']}
        must_present = {
            'prepare': ['Sixth CUDA launch-timeout interruption', "DEST=ROOT/'evo_nas_cuda_recovery13'", "OLD=ROOT/'evo_nas_cuda_recovery12'",
                        fac12['run_id'], fac12['checkpoint_sha256'], cur12['config_sha256'], cur12['receipt_sha256'],
                        "failure['completed_epochs']==33", "checkpoint['global_step']==%d" % fac12['global_step'], "glob('epoch=034*')",
                        "'cl829-mtr-womd-s20261006-a0013'", 'epoch33, repeat incomplete epoch34'],
            'driver': ['evo_nas_cuda_recovery13', 'fr13'], 'read_current': ['fr13', 'a0013'],
            'stage': ['nas_cuda_recovery13', 'prepare_resume13.py', 'CL829_PREP13', "root/'fr12/s20261006/exit.json'"],
            'launch': ['Sixth CUDA-timeout', 'epoch33', R13, D13, "root/'fr12/s20261006/exit.json'", "not (root/'fr13').exists()"],
            'verify': ['fr13', 'a0013', "step['epoch']==34", str(fac12['global_step'] + 2), "at_completed_epoch']==33",
                       "first['global_step']==%d" % fac12['global_step'], C13, 'evo_nas_cuda_recovery12/MTR_WOMD_S20261006_NAS.json']}
        for kind in must_absent:
            found = [t for t in must_absent[kind] if t in rendered[kind]]
            missing = [t for t in must_present[kind] if t not in rendered[kind]]
            if found or missing:
                leftovers[kind] = {'old_tokens_left': found, 'new_tokens_missing': missing}
    case('R3_forward_render_12_to_13', 'renders without Stop; reference line sets hold; no a0012-era token left; a0013 tokens present',
         r3_stop is None and not leftovers, stop=r3_stop, problems=leftovers, facts=fac12)

    # ---------------- must-fail variants (each one changed field)
    shifted = dict(a0011, global_step=a0011['global_step'] + 1)
    try:
        mf1 = ns['render_first'](11, a0010, shifted, cur11, t11, ref)['prepare'] == f12['prepare']
        mf1_detail = 'rendered; equals manual = %s' % mf1
    except Stop as stop:
        mf1, mf1_detail = False, 'Stop %s' % stop.reason
    case('MF1_shifted_global_step_not_equal_to_manual', 'R1 equality fails when one fact is off by one', mf1 is False, detail=mf1_detail)
    ref2 = dict(ref, prepare=ref['prepare'][1:])
    case('MF2_reference_lines_changed', 'Stop render_changed_lines_differ',
         stop_of(lambda: ns['render_first'](11, a0010, a0011, cur11, t11, ref2)) == 'render_changed_lines_differ')
    t12b = dict(t12, prepare=t12['prepare'].replace('Fifth CUDA launch-timeout interruption', 'FIFTH CUDA launch-timeout interruption'))
    case('MF3_template_key_absent', 'Stop render_key_absent_from_template',
         stop_of(lambda: ns['render_first'](12, a0011, fac12, cur12, t12b, ref)) == 'render_key_absent_from_template')
    mapped = (a0011['run_id'], a0011['config_sha256'], a0011['receipt_sha256'], a0011['checkpoint_sha256'])
    tokens = [t for t in re.findall(r'[0-9a-f]{64}', f12['prepare']) if t not in mapped]
    digits = None
    for t in tokens:
        for m in re.finditer(r'\d{6}', t):
            if m.group() not in re.sub(r'[0-9a-f]{16,}', '', f12['prepare']):
                digits = m.group()
                break
        if digits:
            break
    prev_hex = dict(a0011, global_step=int(digits))
    case('MF4_mapping_corrupts_hex_token', 'Stop render_hex_token_corrupted (old global step found only inside a digest)',
         stop_of(lambda: ns['render_first'](12, prev_hex, fac12, cur12, t12, ref)) == 'render_hex_token_corrupted', digits=digits)
    case('MF5_ordinal_exhausted', 'Stop ordinal_list_exhausted',
         stop_of(lambda: ns['render_first'](12, a0011, fac12, dict(cur12, ordinal_index=11), t12, ref)) == 'ordinal_list_exhausted')
    t12c = dict(t12, stage=t12['stage'].replace('\nfiles=', '\nfiles={}\nfiles=', 1))
    case('MF6_stage_two_files_lines', 'Stop stage_template_files_line',
         stop_of(lambda: ns['render_first'](12, a0011, fac12, cur12, t12c, ref)) == 'stage_template_files_line')

    results['failed_cases'] = bad
    results['result'] = 'PASS' if not bad else 'FAIL'
    with open(str(out / 'RENDER_RESULTS.json'), 'x', encoding='utf-8') as h:
        json.dump(results, h, indent=2, sort_keys=True, default=str)
    print('RESULT %s %d/%d' % (results['result'], len(results['cases']) - len(bad), len(results['cases'])))


if __name__ == '__main__':
    main()
