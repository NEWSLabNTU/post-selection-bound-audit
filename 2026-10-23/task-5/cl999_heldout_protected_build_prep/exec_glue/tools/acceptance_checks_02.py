"""CL999A supplement 01 acceptance checks (version 02 of acceptance_checks.py, which is kept with its r1 results).

usage: python -I -B TOOLS/acceptance_checks_02.py {p0|p1v2|p2|p3|p4|p5|p8|stream} RUN
RUN is the rehearsal directory checked (r2 for every check; p1v2 also takes the r1 directory, whose saved trace it
re-reads without running anything).  Writes only under RUN/checks.  Prints one JSON line and 'CHECK <name> PASS|FAIL'.
Exit 0 only when the must-pass case passes and every single-field violation is refused.
"""
import ast
import copy
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RUN = Path(sys.argv[2]).resolve()
CODE = RUN / 'code'
CHECKS = RUN / 'checks'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
# Ruling 4: only the fragments the dispatch writes.  Path names: truth, 真值, sealed, 封存, confirmation, judgement
# (dispatch constraint 3); H5 files: '.h5' (dispatch constraint 1, "不读留出场景或 H5").
DISPATCH_TOKENS = ('truth', '真值', 'sealed', '封存', 'confirmation', 'judgement', '.h5')


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def driver_of(run):
    """(driver module, driver file name, loader module or None) of a rehearsal directory (r1 or r2)."""
    if (run / 'code/apply_heldout_r2.py').exists():
        sys.path.insert(0, str(run / 'code'))
        return load_module(run / 'code/apply_heldout_r2.py', 'driver_r2_under_check'), 'apply_heldout_r2.py', \
            load_module(run / 'code/load_heldout.py', 'load_heldout')
    return load_module(run / 'code/apply_heldout.py', 'driver_r1_under_check'), 'apply_heldout.py', None


def config_of(run, mod, lh):
    if lh is None:
        sha = (run / 'input/config.sha256').read_text(encoding='ascii').strip()
        return mod.load_config(run / 'input/config.json', sha)[:3], run / 'input/config.json'
    sha = (run / 'input/config_loader.sha256').read_text(encoding='ascii').strip()
    return mod.load_config(run / 'input/config_loader.json', sha, lh)[:3], run / 'input/config_loader.json'


def refused(call, mod):
    try:
        call()
    except mod.Refused as exc:
        return f'REFUSED: {exc}'
    return 'ACCEPTED'


# ---- P0 ------------------------------------------------------------------------------------------------------------
def p0():
    mod, name, _ = driver_of(RUN)
    observed = mod.verify_code(CODE)
    flip = CHECKS / 'p0_flip_loader'
    shutil.copytree(CODE, flip)
    data = bytearray((flip / 'load_heldout.py').read_bytes())
    data[-1] ^= 1
    (flip / 'load_heldout.py').write_bytes(bytes(data))
    flipped = refused(lambda: mod.verify_code(flip), mod)
    extra = CHECKS / 'p0_extra'
    shutil.copytree(CODE, extra)
    (extra / 'numpy.py').write_bytes(b'')
    shadow = refused(lambda: mod.verify_code(extra), mod)
    ok = (name == 'apply_heldout_r2.py' and len(observed) == len(mod.expected_code()) + 1 and 'load_heldout.py' in observed
          and mod.v5_manifest_digest() == mod.V5_MANIFEST_SHA256
          and flipped.startswith('REFUSED: load_heldout.py') and shadow.startswith('REFUSED: unexpected file'))
    return ok, {'pass_case_files_checked': len(observed), 'load_heldout_py': observed.get('load_heldout.py'),
                'v5_manifest': mod.v5_manifest_digest(), 'one_byte_flip_in_load_heldout_py': flipped,
                'shadow_numpy_py': shadow}


# ---- P1 version 2 (ruling 4) --------------------------------------------------------------------------------------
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


def token_hit(text):
    low = text.lower()
    return [t for t in DISPATCH_TOKENS if t in low]


def classify_v2(events, run, mod, driver_name, declared, roots):
    code = run / 'code'
    bound = {str(code / rel) for rel in mod.expected_code()} | {str(code / driver_name)}
    code_dirs = {str(code)} | {str(code / d) for d in ('cl449', 'cl131', 'cl162')}
    runtime_prefixes = ('/mnt/evo/thsxw/unitraj_av2_v1/env/', '/usr/lib', '/lib', '/usr/lib64', '/lib64',
                        '/etc/ld.so.cache', '/usr/share/', '/usr/local/lib')
    allowed = [run / 'input', *declared, *roots, run / 'private']
    probe = json.loads(Path(run / ('input/config_loader.json' if driver_name.endswith('_r2.py') else 'input/config.json'))
                       .read_bytes())['denied_probe']
    counts, violations, tokens, denied = {}, [], {}, {'denied': 0, 'opened': 0, 'other_error': 0}
    for path, flags, rc, err in events:
        text = str(Path(path) if path.startswith('/') else run / path)
        if text == probe:
            denied['denied' if rc < 0 and err == 'EACCES' else 'opened' if rc >= 0 else 'other_error'] += 1
            continue
        if rc < 0 or 'O_PATH' in flags:
            counts['failed_or_path_only'] = counts.get('failed_or_path_only', 0) + 1
            continue
        if text.startswith(str(code) + '/') or text == str(code):
            if text in bound:
                kind = 'code_bound_file'
            elif text in code_dirs and 'O_DIRECTORY' in flags:
                kind = 'code_directory'
            else:
                kind = 'code_unbound'
                violations.append(text)
        elif text.startswith(runtime_prefixes):
            kind = 'runtime'
        elif text.startswith(('/proc/', '/sys/', '/dev/')):
            kind = 'pseudo'
        elif text.startswith('/etc/'):
            kind = 'system_config'
        elif mod.inside(Path(text), allowed):
            kind = 'input_or_private'
        else:
            kind = 'outside'
            violations.append(text)
        counts[kind] = counts.get(kind, 0) + 1
        if kind != 'code_bound_file':
            hit = token_hit(text)
            if hit:
                violations.append(text)
                tokens[text] = hit
    return counts, sorted(set(violations)), tokens, denied


def p1v2():
    mod, driver_name, lh = driver_of(RUN)
    (cfg_parts, cfg_path) = config_of(RUN, mod, lh)
    _, declared, roots = cfg_parts
    lines = (RUN / 'private/read.trace').read_text(encoding='utf-8', errors='replace').splitlines()
    events = parse_trace(lines)
    counts, violations, tokens, denied = classify_v2(events, RUN, mod, driver_name, declared, roots)
    plants = {
        'h5_outside': '999 openat(AT_FDCWD, "/home/thsxw/cl131/somewhere/source.h5", O_RDONLY|O_CLOEXEC) = 7</x>',
        'unbound_file_in_code_root': f'999 openat(AT_FDCWD, "{RUN}/code/extra_module.py", O_RDONLY|O_CLOEXEC) = 7</x>',
        'token_in_runtime_path': '999 openat(AT_FDCWD, "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/lib/truth_table.py", '
                                 'O_RDONLY|O_CLOEXEC) = 7</x>',
    }
    planted = {}
    for key, line in plants.items():
        _, viol, _, _ = classify_v2(parse_trace(lines + [line]), RUN, mod, driver_name, declared, roots)
        planted[key] = sorted(set(viol) - set(violations))
    want_paths = {'h5_outside': ['/home/thsxw/cl131/somewhere/source.h5'],
                  'unbound_file_in_code_root': [f'{RUN}/code/extra_module.py'],
                  'token_in_runtime_path': ['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/lib/truth_table.py']}
    env_meta = sorted({str(Path(p)) for p, f, rc, e in events if rc >= 0 and 'scenarionet' in p})
    config_row = 'not run (r1 driver)'
    if lh is not None:  # r2: a configuration that declares an H5 read root is refused at the configuration stage
        bad = json.loads(cfg_path.read_bytes())
        bad['read_roots'] = bad['read_roots'] + ['/home/thsxw/cl131/somewhere/source.h5']
        raw = json.dumps(bad, indent=1, sort_keys=True).encode('utf-8')
        CHECKS.mkdir(exist_ok=True)
        (CHECKS / 'p1v2_config_h5_root.json').write_bytes(raw)
        config_row = refused(lambda: mod.load_config(CHECKS / 'p1v2_config_h5_root.json', mod.sha_bytes(raw), lh), mod)
    ok = (not violations and denied['denied'] >= 1 and denied['opened'] == 0 and planted == want_paths
          and (lh is None or config_row.startswith('REFUSED: declared input path not allowed')))
    return ok, {'run': str(RUN), 'driver': driver_name, 'events': len(events), 'open_classes': counts,
                'violations': violations, 'token_hits': tokens, 'denied_probe': denied,
                'scenarionet_metadata_opened_and_token_checked': env_meta, 'planted_flagged': planted,
                'config_with_h5_root': config_row,
                'dispatch_tokens': list(DISPATCH_TOKENS)}


# ---- P2 ------------------------------------------------------------------------------------------------------------
def p2():
    mod, _, lh = driver_of(RUN)
    from handoff import FIELDS, load

    (cfg, _, _), _ = config_of(RUN, mod, lh)
    passed = {}
    for sid, entry in cfg['systems'].items():
        receipt = mod.load_receipt(entry['receipt'], int(sid))
        arrays, identity = mod.load_handoff(entry['handoff'], receipt, int(sid), 'standin', load)
        passed[sid] = {'fields': len(arrays), 'mode': identity['mode']}
    sid = '20261006'
    entry = cfg['systems'][sid]
    receipt = mod.load_receipt(entry['receipt'], int(sid))
    as_real = refused(lambda: mod.load_handoff(entry['handoff'], receipt, int(sid), 'real', load), mod)
    last = entry['handoff']['sha256'][-1]
    flipped = dict(entry['handoff'], sha256=entry['handoff']['sha256'][:-1] + ('0' if last != '0' else '1'))
    wrong_digest = refused(lambda: mod.load_handoff(flipped, receipt, int(sid), 'standin', load), mod)
    ok = (all(v['fields'] == len(FIELDS) == 56 and v['mode'] == 'standin' for v in passed.values())
          and as_real.startswith('REFUSED') and wrong_digest.startswith('REFUSED'))
    return ok, {'pass_case': passed, 'standin_loaded_as_real': as_real, 'handoff_digest_one_hex_changed': wrong_digest}


# ---- P3 ------------------------------------------------------------------------------------------------------------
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


def run_driver(cfg_path, private, out=subprocess.DEVNULL, trace=None):
    sha = hashlib.sha256(Path(cfg_path).read_bytes()).hexdigest()
    private.mkdir(parents=True)
    (private / 'runtime').mkdir()
    cmd = [PY, '-I', '-B', str(CODE / 'apply_heldout_r2.py'), str(cfg_path), sha, str(private)]
    if trace:
        cmd = ['strace', '-f', '-qq', '-yy', '-e', 'trace=open,openat,openat2', '-o', str(trace)] + cmd
    env = {'PATH': '/usr/bin:/bin', 'OMP_NUM_THREADS': '4', 'CUDA_VISIBLE_DEVICES': '',
           'TMPDIR': str(private / 'runtime'), 'HOME': str(private / 'runtime')}
    done = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.DEVNULL, env=env, timeout=900)
    return done.returncode


def stream():
    """The driver refuses when its standard output is not /dev/null (P3 must-pass clause, checked on r2)."""
    target = CHECKS / 'stream'
    target.mkdir()
    with (target / 'stdout.txt').open('wb') as handle:
        rc = run_driver(RUN / 'input/config_loader.json', target / 'private', out=handle, trace=target / 'trace')
    files = sorted(p.name for p in (target / 'private').iterdir() if p.name != 'runtime')
    public = (target / 'private/PUBLIC.json').read_text() if (target / 'private/PUBLIC.json').exists() else None
    error = (target / 'private/apply_error.txt').read_text().strip().splitlines()[-1]
    opens = [p for p, f, r, e in parse_trace((target / 'trace').read_text(errors='replace').splitlines())
             if r >= 0 and (p.startswith(str(RUN / 'input')) or p.startswith('/home/thsxw/cl131/'))]
    ok = (rc == 3 and files == ['PUBLIC.json', 'apply_error.txt'] and public == '{"decision_coverage":null,"exit_status":3,"merged_bit":0}'
          and 'requires private standard streams' in error and (target / 'stdout.txt').stat().st_size == 0 and not opens)
    return ok, {'rc': rc, 'private_files': files, 'public': public, 'error_last_line': error,
                'stdout_bytes': (target / 'stdout.txt').stat().st_size, 'input_opens': opens}


# ---- P4 ------------------------------------------------------------------------------------------------------------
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
    per_system, first_meta = {}, None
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


# ---- P5 ------------------------------------------------------------------------------------------------------------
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
    sources = {name: (CODE / name).read_text(encoding='utf-8') for name in ('apply_heldout_r2.py', 'load_heldout.py')}
    hits = {name: scan(text) for name, text in sources.items()}
    files = sorted(str(p.relative_to(CODE)) for p in CODE.rglob('*') if p.is_file())
    label_files = [f for f in files if Path(f).stem in FORBIDDEN_NAMES]
    evidence = json.loads((RUN / 'private/driver_evidence.json').read_bytes())
    loaded = sorted(n for n in evidence['modules_from_code_root'] if set(n.split('.')) & FORBIDDEN_NAMES)
    planted = scan(sources['load_heldout.py'] + '\nimport postlabel\n')
    ok = (not any(hits.values()) and not label_files and not loaded and evidence['label_join_count'] == 0
          and planted == ['postlabel'] and 'load_heldout' in evidence['modules_from_code_root'])
    return ok, {'forbidden_names': hits, 'code_root_label_files': label_files, 'label_modules_loaded': loaded,
                'modules_loaded_from_code_root': len(evidence['modules_from_code_root']),
                'loader_used': evidence.get('loader'), 'label_join_count': evidence['label_join_count'],
                'planted_import_postlabel_in_loader': planted}


# ---- P8 (ruling 2): real mode refused at the configuration stage, before any input is parsed ----------------------
def p8():
    mod, _, lh = driver_of(RUN)
    base_path = RUN / 'input/config_real_standin.json'
    base_raw = base_path.read_bytes()
    base = json.loads(base_raw)
    out = CHECKS / 'p8'
    out.mkdir()

    def write(name, cfg):
        raw = json.dumps(cfg, indent=1, sort_keys=True).encode('utf-8')
        (out / name).write_bytes(raw)
        return out / name, hashlib.sha256(raw).hexdigest()

    def flip_hex(h):
        return h[:-1] + ('0' if h[-1] != '0' else '1')

    accepted = mod.load_config(base_path, hashlib.sha256(base_raw).hexdigest(), lh)
    pass_case = {'allowed_splits': list(accepted[3]), 'mode': [accepted[0]['input_mode'], accepted[0]['handoff_mode']]}
    signed_copy = out / 'APPROVAL_RECORD_7B_SIGNED_altered.md'
    signed_copy.write_bytes(Path(base['approval']['signed']['path']).read_bytes() + b'\n')
    variants = {}
    v = copy.deepcopy(base); v['approval']['draft']['sha256'] = flip_hex(v['approval']['draft']['sha256'])
    variants['approval_draft_digest_one_hex'] = v
    v = copy.deepcopy(base); v['approval']['signed'] = {'path': str(signed_copy),
                                                        'sha256': hashlib.sha256(signed_copy.read_bytes()).hexdigest()}
    variants['approval_signed_file_altered'] = v
    v = copy.deepcopy(base); del v['approval']
    variants['approval_missing'] = v
    v = copy.deepcopy(base); v['systems']['20261007']['handoff']['path'] = str(out / 'no_such_handoff.bin')
    variants['handoff_path_missing'] = v
    v = copy.deepcopy(base); v['systems']['20261008']['handoff']['sha256'] = flip_hex(v['systems']['20261008']['handoff']['sha256'])
    variants['handoff_digest_one_hex'] = v
    v = copy.deepcopy(base); v['protected_receipt_fields']['coverage'] = 'coverage_counts'
    variants['protected_receipt_field_name_absent'] = v
    v = copy.deepcopy(base); del v['protected_receipt_fields']['source']
    variants['protected_receipt_role_unmapped'] = v
    v = copy.deepcopy(base); v['authorized_split'] = 'dev'
    variants['authorized_split_dev'] = v
    v = copy.deepcopy(base); v['systems']['20261006']['heldout_inputs']['folds_csv'] = '/home/thsxw/cl131/x/folds.csv'
    variants['loader_spec_with_folds_key'] = v
    results = {}
    for name, cfg in variants.items():
        path, sha = write(f'{name}.json', cfg)
        results[name] = refused(lambda: mod.load_config(path, sha, lh), mod)
    # process level: the driver itself, under strace, on two variants.  The configuration stage may hash declared files
    # (ruling 2: digests only, contents not parsed); it never opens the cache or ledger stores or the reference assets
    # (only the loader and the apply step do), and a handoff is opened at most once there (the hash).  The approval
    # check comes before any hashing, so the approval variant opens no handoff at all.
    handoffs = {base['systems'][s]['handoff']['path'] for s in base['systems']}
    late = sorted({base['systems'][s]['heldout_inputs'][k] for s in base['systems'] for k in ('cache_dir', 'ledger_dir')}
                  | {base['reference_assets_dir']})
    process = {}
    for name in ('approval_draft_digest_one_hex', 'handoff_digest_one_hex'):
        path = out / f'{name}.json'
        trace = out / f'{name}.trace'
        rc = run_driver(path, out / f'{name}_private', trace=trace)
        events = [(p, r) for p, f, r, e in parse_trace(trace.read_text(errors='replace').splitlines()) if r >= 0]
        handoff_counts = {p: sum(1 for q, r in events if q == p) for p in sorted(handoffs)}
        process[name] = {'rc': rc,
                         'public': (out / f'{name}_private/PUBLIC.json').read_text(),
                         'error_last_line': (out / f'{name}_private/apply_error.txt').read_text().strip().splitlines()[-1],
                         'handoff_open_counts': handoff_counts,
                         'opens_under_store_or_asset_dirs': sorted({p for p, r in events
                                                                    if any(p == x or p.startswith(x + '/') for x in late)})}
    ok = (pass_case['allowed_splits'] == ['heldout_rehearsal_split']
          and all(r.startswith('REFUSED') for r in results.values())
          and all(p['rc'] == 3 and not p['opens_under_store_or_asset_dirs'] and 'Refused' in p['error_last_line']
                  and max(p['handoff_open_counts'].values()) <= 1 for p in process.values())
          and not any(process['approval_draft_digest_one_hex']['handoff_open_counts'].values()))
    return ok, {'pass_case_config_stage_accepts_real_standin': pass_case, 'violations': results, 'process_level': process}


# ---- CMP: the field comparison flags a planted difference (refusal case of the rehearsal-match row) ----------------
def cmpneg():
    import contextlib
    import io
    import numpy as np

    sys.path.insert(0, str(RUN / 'tools'))
    import compare_packages_02 as cmp2

    old = Path('/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private')
    plant = CHECKS / 'cmp_plant'
    (plant / 'displacement').mkdir(parents=True)
    rels = ['common.npz', *(f'system_{s}.npz' for s in ('20261006', '20261007', '20261008')),
            *(f'displacement/{s}.json' for s in ('20261006', '20261007', '20261008')), 'displacement/sha256.json',
            'package.json']
    for rel in rels:
        shutil.copyfile(RUN / 'private' / rel, plant / rel)
    with np.load(plant / 'system_20261006.npz', allow_pickle=False) as package:
        arrays = {k: package[k] for k in package.files}
    target = next(k for k in sorted(arrays) if k != 'metadata' and arrays[k].size > 0 and arrays[k].dtype.kind == 'f')
    changed = arrays[target].copy()
    changed.reshape(-1).view(np.uint8)[0] ^= 1
    arrays[target] = changed
    with (plant / 'system_20261006.npz').open('wb') as handle:
        np.savez(handle, **arrays)
    body = json.loads((plant / 'displacement/20261007.json').read_bytes())
    body['system'] = 0  # a top-level value outside the expected-difference table
    (plant / 'displacement/20261007.json').write_bytes(json.dumps(body, sort_keys=True).encode('utf-8'))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = cmp2.main(str(old), str(plant))
    rows = [json.loads(line) for line in out.getvalue().splitlines() if line.startswith('{')]
    npz_row = next(r for r in rows if r['file'] == 'system_20261006.npz')
    json_row = next(r for r in rows if r['file'] == 'displacement/20261007.json')
    flagged_array = [d['name'] for d in npz_row['array_differences'] if d['kind'] == 'array' and d['name'] == target]
    verdict = out.getvalue().strip().splitlines()[-1]
    ok = rc == 1 and flagged_array == [target] and ['system'] in json_row['unexpected_paths']
    return ok, {'planted_array': target, 'array_flagged': flagged_array, 'json_unexpected_paths': json_row['unexpected_paths'],
                'comparator_verdict': verdict, 'comparator_rc': rc}


if __name__ == '__main__':
    sys.stdout.reconfigure(errors='backslashreplace')
    CHECKS.mkdir(exist_ok=True)
    name = sys.argv[1]
    ok, detail = {'p0': p0, 'p1v2': p1v2, 'p2': p2, 'p3': p3, 'p4': p4, 'p5': p5, 'p8': p8, 'stream': stream,
                  'cmpneg': cmpneg}[name]()
    print(json.dumps(detail, ensure_ascii=False, sort_keys=True, default=str))
    print('CHECK', name, 'PASS' if ok else 'FAIL')
    raise SystemExit(0 if ok else 1)
