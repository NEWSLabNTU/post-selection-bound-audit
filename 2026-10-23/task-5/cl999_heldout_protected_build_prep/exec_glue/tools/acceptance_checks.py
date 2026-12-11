"""CL999A acceptance checks P0-P5 for apply_heldout.py, each with a must-pass case and a single-field violation.

usage: python -I -B RUN/tools/acceptance_checks.py {p0|p1|p2|p3|p4|p5} RUN
Runs on 241 against the rehearsal directory RUN. Writes only under RUN/checks. Prints one JSON line and
'CHECK <name> PASS|FAIL'. Exit 0 only when the pass case passes and the violation case is refused.
"""
import ast
import copy
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path

RUN = Path(sys.argv[2]).resolve()
CODE = RUN / 'code'
CHECKS = RUN / 'checks'


def driver():
    spec = importlib.util.spec_from_file_location('apply_heldout_under_check', CODE / 'apply_heldout.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def refused(call, mod):
    try:
        call()
    except mod.Refused as exc:
        return f'REFUSED: {exc}'
    return 'ACCEPTED'


def config(mod):
    sha = (RUN / 'input/config.sha256').read_text(encoding='ascii').strip()
    return mod.load_config(RUN / 'input/config.json', sha)


# ---- P0: every imported module is byte-checked; nothing else may sit in the code root -------------------------------
def p0():
    mod = driver()
    observed = mod.verify_code(CODE)
    flip = CHECKS / 'p0_flip'
    shutil.copytree(CODE, flip)
    target = flip / 'displacement.py'
    data = bytearray(target.read_bytes())
    data[-1] ^= 1
    target.write_bytes(bytes(data))
    flipped = refused(lambda: mod.verify_code(flip), mod)
    extra = CHECKS / 'p0_extra'
    shutil.copytree(CODE, extra)
    (extra / 'numpy.py').write_bytes(b'')
    shadow = refused(lambda: mod.verify_code(extra), mod)
    ok = (len(observed) == len(mod.expected_code()) + 1 and mod.v5_manifest_digest() == mod.V5_MANIFEST_SHA256
          and flipped.startswith('REFUSED: displacement.py') and shadow.startswith('REFUSED: unexpected file'))
    return ok, {'pass_case_modules_checked': len(observed), 'v5_manifest': mod.v5_manifest_digest(),
                'one_byte_flip_in_displacement_py': flipped, 'shadow_numpy_py': shadow}


# ---- P1: read set = bound code, declared label-free inputs, runtime; config cannot declare an H5 -------------------
OPEN = re.compile(r'^(\d+)\s+(openat2?|open)\((.*)$')
RESUMED = re.compile(r'^(\d+)\s+<\.\.\. (openat2?|open) resumed>(.*)$')
CALL = re.compile(r'^(?:[A-Z_]+(?:<[^>]*>)?, )?"((?:[^"\\]|\\.)*)", ([A-Z_|0-9x]+)')
RESULT = re.compile(r'\)\s+=\s+(-?\d+)(?:<[^>]*>)?(?:\s+([A-Z]+))?')


def parse_trace(lines):
    pending, events = {}, []
    for line in lines:
        m = OPEN.match(line)
        if m:
            pid, _, rest = m.groups()
            call = CALL.match(rest)
            if not call:
                continue
            if '<unfinished ...>' in rest:
                pending[pid] = call.groups()
                continue
            result = RESULT.search(rest)
            if result:
                events.append((*call.groups(), int(result.group(1)), result.group(2)))
            continue
        m = RESUMED.match(line)
        if m and m.group(1) in pending:
            result = RESULT.search(m.group(3))
            if result:
                events.append((*pending.pop(m.group(1)), int(result.group(1)), result.group(2)))
    return events


def classify(events, mod, declared, roots):
    prefixes_runtime = ('/mnt/evo/thsxw/unitraj_av2_v1/env/', '/usr/lib', '/lib', '/usr/lib64', '/lib64',
                        '/etc/ld.so.cache', '/usr/share/', '/usr/local/lib')
    allowed = [CODE, RUN / 'input/config.json', *declared, *roots, RUN / 'private']
    denied_probe = json.loads((RUN / 'input/config.json').read_bytes())['denied_probe']
    counts, violations, probe = {}, [], {'denied': 0, 'opened': 0, 'other_error': 0}
    for path, flags, rc, err in events:
        full = Path(path) if path.startswith('/') else RUN / path
        text = str(full)
        if text == denied_probe:
            outcome = 'denied' if rc < 0 and err == 'EACCES' else 'opened' if rc >= 0 else 'other_error'
            probe[outcome] += 1
            continue
        if rc < 0 or 'O_PATH' in flags:
            counts['failed_or_path_only'] = counts.get('failed_or_path_only', 0) + 1
            continue
        if text.startswith(prefixes_runtime):
            kind = 'runtime'
        elif text.startswith(('/proc/', '/sys/', '/dev/')):
            kind = 'pseudo'
        elif text.startswith('/etc/'):
            kind = 'system_config'
        elif mod.inside(full, allowed):
            kind = 'code_input_private'
        else:
            kind = 'other'
        counts[kind] = counts.get(kind, 0) + 1
        if kind in ('other', 'code_input_private') and mod.forbidden_path(full):
            violations.append(text)
        elif kind == 'other':
            violations.append(text)
    return counts, sorted(set(violations)), probe


def p1():
    mod = driver()
    cfg, declared, roots = config(mod)
    lines = (RUN / 'private/read.trace').read_text(encoding='utf-8', errors='replace').splitlines()
    counts, violations, probe = classify(parse_trace(lines), mod, declared, roots)
    planted = lines + ['999 openat(AT_FDCWD, "/home/thsxw/cl131/somewhere/source.h5", O_RDONLY|O_CLOEXEC) = 7</x>']
    _, planted_violations, _ = classify(parse_trace(planted), mod, declared, roots)
    bad = json.loads((RUN / 'input/config.json').read_bytes())
    bad['read_roots'] = bad['read_roots'] + ['/home/thsxw/cl131/somewhere/source.h5']
    CHECKS.mkdir(exist_ok=True)
    raw = json.dumps(bad, indent=1, sort_keys=True).encode('utf-8')
    (CHECKS / 'p1_config.json').write_bytes(raw)
    cfg_result = refused(lambda: mod.load_config(CHECKS / 'p1_config.json', mod.sha_bytes(raw)), mod)
    ok = (not violations and probe['denied'] >= 1 and probe['opened'] == 0
          and planted_violations == ['/home/thsxw/cl131/somewhere/source.h5']
          and cfg_result.startswith('REFUSED: declared input path not allowed'))
    return ok, {'open_classes': counts, 'violations': violations, 'denied_probe': probe,
                'planted_h5_open_flagged': planted_violations, 'config_with_h5_root': cfg_result}


# ---- P2: handoffs only by configured path + receipt digest; mode must match ----------------------------------------
def p2():
    mod = driver()
    sys.path.insert(0, str(CODE))
    from handoff import FIELDS, load

    cfg, _, _ = config(mod)
    passed = {}
    for sid, entry in cfg['systems'].items():
        receipt = mod.load_receipt(entry['receipt'], int(sid))
        arrays, identity = mod.load_handoff(entry['handoff'], receipt, int(sid), 'standin', load)
        passed[sid] = {'fields': len(arrays), 'mode': identity['mode']}
    sid = '20261006'
    entry = cfg['systems'][sid]
    receipt = mod.load_receipt(entry['receipt'], int(sid))
    as_real = refused(lambda: mod.load_handoff(entry['handoff'], receipt, int(sid), 'real', load), mod)
    flipped = dict(entry['handoff'], sha256=entry['handoff']['sha256'][:-1] + ('0' if entry['handoff']['sha256'][-1] != '0' else '1'))
    wrong_digest = refused(lambda: mod.load_handoff(flipped, receipt, int(sid), 'standin', load), mod)
    heldout = refused(lambda: mod.load_heldout_system(), mod)
    ok = (all(v['fields'] == len(FIELDS) == 56 and v['mode'] == 'standin' for v in passed.values())
          and as_real.startswith('REFUSED') and wrong_digest.startswith('REFUSED') and heldout.startswith('REFUSED'))
    return ok, {'pass_case': passed, 'standin_loaded_as_real': as_real, 'handoff_digest_one_hex_changed': wrong_digest,
                'heldout_loader': heldout}


# ---- P3: only exit status, counts and the joint bit are public ----------------------------------------------------
COVERAGE_FIELDS = {'expected_rows', 'observed_rows', 'expected_duplicates', 'observed_duplicates', 'missing', 'unexpected'}


def public_ok(body, rc, bit):
    return (isinstance(body, dict) and set(body) == {'exit_status', 'merged_bit', 'decision_coverage'}
            and body['exit_status'] == rc and body['merged_bit'] == bit
            and (body['decision_coverage'] is None or (set(body['decision_coverage']) == COVERAGE_FIELDS
                 and all(type(v) is int for v in body['decision_coverage'].values()))))


def p3():
    body = json.loads((RUN / 'PUBLIC.json').read_bytes())
    rc = int((RUN / 'RC').read_text().strip())
    bit = int((RUN / 'PASS').read_text().strip())
    leaked = dict(body, member_count=3)
    ok = public_ok(body, rc, bit) and not public_ok(leaked, rc, bit)
    return ok, {'public_fields': sorted(body), 'exit_status': body['exit_status'], 'merged_bit': body['merged_bit'],
                'coverage_fields': sorted(body['decision_coverage'] or {}),
                'extra_member_count_field': 'ACCEPTED' if public_ok(leaked, rc, bit) else 'REFUSED'}


# ---- P4: sealed package per system, spec section 8 plus the v1.1 list, every file digested -------------------------
COMMON_FIELDS = ('keys', 'alpha', 'recording', 'day', 'vehicle', 'city', 'date', 'eligibility', 'exposure', 'codes')
EXPOSURE_FIELDS = ('daily_flags', 'tight_hit_keys', 'wide_hit_keys', 'pipeline_sha256')
ACTION_FIELDS = {'S0': None, 'C_med': None, 'calibration_fallback': None, 'N6': ('score', 'ungated_step', 'acted', 'output'),
                 'N6_1se': None, 'M1': ('acted', 'output'), 'M2': ('mapping', 'map_sha256', 'counts', 'score', 'acted', 'output'),
                 'S': ('score', 'ungated_row', 'acted', 'output'), 'W_N6': ('pool', 'system', 'recordings'),
                 'W_S': ('pool', 'system', 'recordings'), 'A_S': ('acted', 'menus'), 'P_diff': None,
                 'cells': ('cuts', 'quintile', 'L_band', 'counts', 'unavailable', 'status'), 'n6_pool_counts': None,
                 's_nonfinite': None, 'references': ('H_cv', 'H_cv_tau0', 'G_direct', 'G_direct_forced', 'P_del')}
V11_FIELDS = ('selected_rows', 'acted', 'n6_acted', 'first', 'second', 'top1_change', 'nearest_change', 'placebo_seed',
              'placebo_members', 'checks', 'system', 'keys', 'alpha', 'ledger_digests', 'mapping', 'weight_counts',
              'code_digests')
GROUP_FIELDS = ('distance', 'cut', 'members', 'pi', 'sigma')


def npz_meta(path):
    import numpy as np
    with np.load(path, allow_pickle=False) as package:
        return json.loads(package['metadata'].tobytes())


def system_missing(meta):
    missing = [f for f in ('actions', 'bindings', 'action_identity') if f not in meta]
    actions = meta.get('actions', {})
    for name, fields in ACTION_FIELDS.items():
        if name not in actions:
            missing.append(f'actions.{name}')
        elif fields:
            missing.extend(f'actions.{name}.{f}' for f in fields if f not in (actions[name] or {}))
    missing.extend(f'bindings.{f}' for f in ('ledger', 'references', 'fit_handoff', 'inputs') if f not in meta.get('bindings', {}))
    return missing


def p4():
    import hashlib
    private = RUN / 'private'
    manifest = json.loads((private / 'seal_manifest.json').read_bytes())
    digest_errors = []
    for rel, sha in manifest['shared'].items():
        if hashlib.sha256((private / rel).read_bytes()).hexdigest() != sha:
            digest_errors.append(rel)
    for sid, files in manifest['systems'].items():
        for kind, rel in (('system_npz', f'system_{sid}.npz'), ('displacement_json', f'displacement/{sid}.json')):
            if hashlib.sha256((private / rel).read_bytes()).hexdigest() != files[kind]:
                digest_errors.append(rel)
    common = npz_meta(private / 'common.npz')
    missing = [f'common.{f}' for f in COMMON_FIELDS if f not in common]
    missing += [f'common.exposure.{f}' for f in EXPOSURE_FIELDS if f not in common.get('exposure', {})]
    per_system = {}
    first_meta = None
    for sid in manifest['systems']:
        meta = npz_meta(private / f'system_{sid}.npz')
        first_meta = first_meta or meta
        body = json.loads((private / f'displacement/{sid}.json').read_bytes())
        miss = system_missing(meta) + [f'v1.1.{f}' for f in V11_FIELDS if f not in body]
        for group in ('first', 'second'):
            miss += [f'v1.1.{group}.{f}' for f in GROUP_FIELDS if f not in body.get(group, {})]
        per_system[sid] = miss
    package = json.loads((private / 'package.json').read_bytes())
    broken = copy.deepcopy(first_meta)
    del broken['actions']['M2']['map_sha256']
    violation = system_missing(broken)
    ok = (not digest_errors and not missing and not any(per_system.values()) and 'staged_utc' in package
          and violation == ['actions.M2.map_sha256'])
    return ok, {'digest_errors': digest_errors, 'common_missing': missing, 'system_missing': per_system,
                'files_in_manifest': len(manifest['shared']) + 2 * len(manifest['systems']),
                'seal_time_field': 'staged_utc' in package, 'm2_digest_removed': violation}


# ---- P5: no label-join code path ----------------------------------------------------------------------------------
FORBIDDEN_NAMES = {'bands', 'postlabel', 'postlabel_analysis', 'day_bands', 'stat_inference', 'h5py', 'labels',
                   'label_variants', 'truth', 'read_after_connection', 'apply_increments', 'check_closure',
                   'check_anchor', 'check_geometry', 'placebo', 'registered_batch', 'apply_synthetic'}


def scan(source):
    hits = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            hits.update(part for alias in node.names for part in alias.name.split('.') if part in FORBIDDEN_NAMES)
        elif isinstance(node, ast.ImportFrom):
            names = (node.module or '').split('.') + [alias.name for alias in node.names]
            hits.update(n for n in names if n in FORBIDDEN_NAMES)
        elif isinstance(node, ast.Attribute) and node.attr in FORBIDDEN_NAMES:
            hits.add(node.attr)
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            hits.add(node.id)
    return sorted(hits)


def p5():
    source = (CODE / 'apply_heldout.py').read_text(encoding='utf-8')
    hits = scan(source)
    files = sorted(str(p.relative_to(CODE)) for p in CODE.rglob('*') if p.is_file())
    label_files = [f for f in files if Path(f).stem in FORBIDDEN_NAMES]
    evidence = json.loads((RUN / 'private/driver_evidence.json').read_bytes())
    loaded = sorted(n for n in evidence['modules_from_code_root'] if set(n.split('.')) & FORBIDDEN_NAMES)
    planted = scan(source + '\nimport postlabel\n')
    ok = not hits and not label_files and not loaded and evidence['label_join_count'] == 0 and planted == ['postlabel']
    return ok, {'driver_forbidden_names': hits, 'code_root_label_files': label_files, 'label_modules_loaded': loaded,
                'modules_loaded_from_code_root': len(evidence['modules_from_code_root']),
                'label_join_count': evidence['label_join_count'], 'planted_import_postlabel': planted}


if __name__ == '__main__':
    sys.stdout.reconfigure(errors='backslashreplace')
    CHECKS.mkdir(exist_ok=True)
    name = sys.argv[1]
    ok, detail = {'p0': p0, 'p1': p1, 'p2': p2, 'p3': p3, 'p4': p4, 'p5': p5}[name]()
    print(json.dumps(detail, ensure_ascii=False, sort_keys=True, default=str))
    print('CHECK', name, 'PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)
