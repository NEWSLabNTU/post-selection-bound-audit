"""CL v0.84 P1: source proof paths used by R14-r2 -- DRAFT_NOT_FROZEN.  Local and read-only over SHA-bound copies;
writes R14_R2_PROOF.json (new file) only when run as a script.

type_condition_proof: what one log line `Warning: object type in data is not a selected type for scene_id=<sid>`
means, from the bound source alone (approval note clause 1 + annex A):
  T0 every file below has its bound SHA;
  T1 the exact text has one print site in the modules the writer process executes (annex A uniqueness, re-done here
     over the bound execution set and the UniTraj modules it imports; other copies are listed, not counted);
  T2 that print is the body of `if obj_types[obj_idx] not in selected_type:` in BaseDataset.get_interested_agents,
     reached only after the object passed the validity check at current_time_index;
  T3 selected_type = [object_type[x] for x in self.config['object_type']], nothing else assigns it;
  T4 config['object_type'] is ['VEHICLE']: E CONFIG literal = bound read config c9986209, both runtime equality
     guards present, ds.config = OmegaConf.create(CONFIG) is the only assignment, CONFIG is never mutated;
  T5 obj_types[i] = object_type[track 'type'] of the scene's own tracks (preprocess -> process -> call);
  T6 the scene_id in the line is the processed scene's metadata.scenario_id, guarded equal to the manifest row.
  Conclusion: a line is printed only when, for the scene named in it, one tracks_to_predict object valid at
  current_time_index has a mapped type code not in [object_type[x] for x in ['VEHICLE']] (so its raw type is not
  'VEHICLE').  No type value or object id is read, inferred or output.
context_code_proof: the code half of R14-r2's context evidence (part B):
  C1 exactly one process_data_chunk call (E native_write, argument 0), on an object made with __new__ (no __init__,
     no load_data, no Pool); native_write has no subprocess / thread / pool call;
  C2 process_data_chunk is one serial for-loop over data_list = the names written to tmp/0.pkl = list(rows);
  C3 one StringIO receives both redirect_stdout and redirect_stderr around the single native_write call and is
     written as native.log;
  C4 = T6.
Limitations are recorded in the output, not hidden."""
import ast
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集')
V4_CONFIG = T5 / 'cl75_driver_v4' / 'stage_b' / 'SERIAL_CONFIG_v4_BOUND.json'
V4_CONFIG_SHA = '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3'
TEXT = 'Warning: object type in data is not a selected type for scene_id='
NEEDLES = ('not a selected type', 'object type in data')
CL61 = T5 / 'cl61_h5_contract' / 'stage0' / 'code'
V4 = T5 / 'cl75_driver_v4'
B0 = T5 / 'cl81_b0_supplement' / 'deploy' / 'task_CL76_supplement_v1'
E_DIR = T5 / 'task_D_batch6_index_gate_native_v0_6' / 'package' / 'E'
SRC = T5 / 'task_D_v0_48_streaming_feasibility' / 'sources'
VENDOR = NL / 'writer_adapter_2026-10-22' / 'vendor' / 'UniTraj'

# role: writer = runs in the writer process while stdout/stderr go to native.log; other_process = bound v4 code that
# runs in the driver / supervisor / parent processes; not_executed = bound or upstream copy that the writer does not
# execute (sys.modules replaced); third_party = local partial copy of an installed package.
DEFAULT_FILES = {
    'base_dataset_provenance.py': (CL61 / 'base_dataset_provenance.py', 'code', 'writer'),
    'run_full_autobot_h5.py': (CL61 / 'run_full_autobot_h5.py', 'code', 'writer'),
    'd_parent.py': (CL61 / 'd_parent.py', 'code', 'other_process'),
    'shared_budget.py': (CL61 / 'shared_budget.py', 'code', 'other_process'),
    'ledger_client.py': (CL61 / 'ledger_client.py', 'code', 'writer'),
    'serial_driver.py': (V4 / 'serial_driver.py', 'code', 'other_process'),
    'dev_filter_confirm.py': (V4 / 'dev_filter_confirm.py', 'code', 'other_process'),
    'expected_set.py': (V4 / 'expected_set.py', 'code', 'other_process'),
    'v4_rules.py': (V4 / 'v4_rules.py', 'code', 'other_process'),
    'verify_full_h5.py': (V4 / 'verify_full_h5.py', 'code', 'other_process'),
    'supervisor.py': (B0 / 'supervisor.py', 'code', 'other_process'),
    'E/run_dynamic_autobot_sample.py': (E_DIR / 'run_dynamic_autobot_sample.py', 'e', 'writer'),
    'E/corrected_target_gate.py': (E_DIR / 'corrected_target_gate.py', 'e', 'writer'),
    'E/frozen_sample_expectations.py': (E_DIR / 'frozen_sample_expectations.py', 'e', 'writer'),
    'E/reservation_semantics_v1.py': (E_DIR / 'reservation_semantics_v1.py', 'e', 'writer'),
    'E/native_h5_ledger_adapter.py': (E_DIR / 'native_h5_ledger_adapter.py', 'e', 'writer'),
    'E/ledger_client.py': (E_DIR / 'ledger_client.py', 'e', 'writer'),
    'E/external_approval_contract.py': (E_DIR / 'external_approval_contract.py', 'e', 'writer'),
    'unitraj/datasets/autobot_dataset.py': (SRC / 'unitraj/datasets/autobot_dataset.py', 'unitraj', 'writer'),
    'unitraj/datasets/base_dataset.py': (SRC / 'unitraj/datasets/base_dataset.py', 'unitraj', 'not_executed'),
    'unitraj/datasets/common_utils.py': (SRC / 'unitraj/datasets/common_utils.py', 'unbound', 'writer'),
    'unitraj/datasets/types.py': (SRC / 'unitraj/datasets/types.py', 'unbound', 'writer'),
    'unitraj/utils/__init__.py': (VENDOR / 'unitraj/utils/__init__.py', 'unbound', 'writer'),
    'unitraj/utils/visualization.py': (VENDOR / 'unitraj/utils/visualization.py', 'unbound', 'writer'),
    'metadrive/scenario/scenario_description.py': (SRC / 'metadrive/scenario/scenario_description.py', 'metadrive', 'third_party'),
    'metadrive/type.py': (SRC / 'metadrive/type.py', 'unbound', 'third_party'),
    'metadrive/scenario/utils.py': (SRC / 'metadrive/scenario/utils.py', 'unbound', 'third_party'),
    'scenarionet/common_utils.py': (SRC / 'scenarionet/common_utils.py', 'unbound', 'third_party'),
}
READ_CONFIG = (T5 / 'task_D_batch6_index_gate_native_v0_6' / 'package' / 'inputs' / 'autobot_read_config.json')
# upstream copies of the same commit (dea7c744) used to show the unbound UniTraj modules are upstream text
UPSTREAM_LF = {'unitraj/datasets/common_utils.py': VENDOR / 'unitraj/datasets/common_utils.py',
               'unitraj/datasets/types.py': VENDOR / 'unitraj/datasets/types.py',
               'unitraj/datasets/autobot_dataset.py': VENDOR / 'unitraj/datasets/autobot_dataset.py'}
SWEEP_ROOTS = {'vendored UniTraj (upstream dea7c744, CRLF)': VENDOR, 'task_D_v0_48 sources': SRC}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def expected_from_config(cfg):
    """bound SHAs: v4 config code_sha256 / e_sha256 / unitraj_source_sha256 / metadrive_sha256 / read_config"""
    exp = {k: cfg['code_sha256'][k] for k in cfg['code_sha256']}
    exp.update({'E/' + k: v for k, v in cfg['e_sha256'].items()})
    exp.update(cfg['unitraj_source_sha256'])
    exp['metadrive/scenario/scenario_description.py'] = cfg['metadrive_sha256']
    exp['read_config'] = cfg['read_config']['sha256']
    return exp


def parse(path):
    text = Path(path).read_bytes().decode('utf-8')
    return text, ast.parse(text)


def parents(tree):
    up = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            up[child] = node
    return up


def print_sites(tree, text_lines):
    """print(...) calls whose literal text contains a needle; exact = f'<TEXT>{scene_id}' and nothing else"""
    sites = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'print'):
            continue
        consts = [c.value for a in node.args for c in ast.walk(a) if isinstance(c, ast.Constant) and isinstance(c.value, str)]
        if not any(n in c for c in consts for n in NEEDLES):
            continue
        a = node.args[0] if len(node.args) == 1 else None
        exact = (isinstance(a, ast.JoinedStr) and len(a.values) == 2 and isinstance(a.values[0], ast.Constant)
                 and a.values[0].value == TEXT and isinstance(a.values[1], ast.FormattedValue)
                 and isinstance(a.values[1].value, ast.Name) and a.values[1].value.id == 'scene_id'
                 and a.values[1].conversion == -1 and a.values[1].format_spec is None and not node.keywords)
        sites.append({'line': node.lineno, 'exact_text_print': exact, 'source': text_lines[node.lineno - 1].strip()})
    return sites


def text_hits(text_lines):
    return [{'line': i + 1, 'source': l.strip()} for i, l in enumerate(text_lines) if any(n in l for n in NEEDLES)]


def find_def(tree, name, cls=None):
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and cls and node.name == cls:
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return item
        if cls is None and isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def unparse(node):
    return ast.unparse(node).strip()


def link(ok, detail, refs):
    return {'ok': bool(ok), 'detail': detail, 'refs': refs}


def build(files=None, expected=None, read_config=READ_CONFIG, sweep=True):
    files = dict(DEFAULT_FILES if files is None else files)
    cfg = None
    if expected is None:
        raw = V4_CONFIG.read_bytes()
        if hashlib.sha256(raw).hexdigest() != V4_CONFIG_SHA:
            raise ValueError('v4 config SHA mismatch')
        cfg = json.loads(raw)
        expected = expected_from_config(cfg)
    inv, sha_bad = [], []
    for key, (path, binding, role) in files.items():
        d = sha(path)
        bound = expected.get(key)
        lf = hashlib.sha256(Path(path).read_bytes().replace(b'\r\n', b'\n')).hexdigest()
        row = {'key': key, 'path': str(path), 'sha256': d, 'sha256_lf_normalised': lf, 'role': role,
               'bound_sha256': bound, 'bound_by': {'code': 'v4 config code_sha256', 'e': 'v4 config e_sha256',
                                                   'unitraj': 'v4 config unitraj_source_sha256',
                                                   'metadrive': 'v4 config metadrive_sha256'}.get(binding),
               'sha_eq_bound': None if bound is None else d == bound}
        if bound is not None and d != bound:
            sha_bad.append(key)
        up = UPSTREAM_LF.get(key)
        if up is not None:
            row['upstream_copy'] = str(up)
            row['lf_eq_upstream_lf'] = lf == hashlib.sha256(Path(up).read_bytes().replace(b'\r\n', b'\n')).hexdigest()
        inv.append(row)
    rc_digest = sha(read_config)
    rc_ok = rc_digest == expected.get('read_config')
    inv.append({'key': 'read_config', 'path': str(read_config), 'sha256': rc_digest, 'role': 'config',
                'bound_sha256': expected.get('read_config'), 'bound_by': 'v4 config read_config.sha256',
                'sha_eq_bound': rc_ok})
    if not rc_ok:
        sha_bad.append('read_config')
    T0 = link(not sha_bad, 'every file with a bound SHA matches it' if not sha_bad else 'SHA mismatch: %s' % sha_bad,
              [r['key'] for r in inv if r['bound_sha256']])

    src, trees, lines = {}, {}, {}
    for key, (path, _, _) in files.items():
        src[key], trees[key] = parse(path)
        lines[key] = src[key].splitlines()

    # T1 print sites
    scan = {}
    for key in files:
        s = print_sites(trees[key], lines[key])
        h = text_hits(lines[key])
        if s or h:
            scan[key] = {'role': files[key][2], 'print_sites': s, 'text_lines': h}
    writer_exact = [(k, p['line']) for k, v in scan.items() if v['role'] == 'writer'
                    for p in v['print_sites'] if p['exact_text_print']]
    writer_other = [(k, h['line']) for k, v in scan.items() if v['role'] == 'writer' for h in v['text_lines']
                    if (k, h['line']) not in writer_exact]
    other_role = [(k, v['role'], [h['line'] for h in v['text_lines']]) for k, v in scan.items() if v['role'] != 'writer']
    T1 = link(len(writer_exact) == 1 and writer_exact[0][0] == 'base_dataset_provenance.py' and not writer_other,
              'writer-executed modules: exact print sites %s; other lines with the needles %s; other roles %s'
              % (writer_exact, writer_other, other_role), ['scan'])
    site = writer_exact[0][1] if len(writer_exact) == 1 else None
    sweep_out = {}
    if sweep:
        for label, root in SWEEP_ROOTS.items():
            hits = []
            for p in sorted(root.rglob('*.py')):
                tl = p.read_bytes().decode('utf-8', errors='replace').splitlines()
                hits += [{'file': p.relative_to(root).as_posix(), **h} for h in text_hits(tl)]
            sweep_out[label] = {'root': str(root), 'py_files': len(list(root.rglob('*.py'))), 'hits': hits}

    # T2 / T3 branch and selected set
    base = trees['base_dataset_provenance.py']
    bl = lines['base_dataset_provenance.py']
    gia = find_def(base, 'get_interested_agents', 'BaseDataset')
    t2_ok, t2_detail, t3_ok, t3_detail = False, 'get_interested_agents not found', False, ''
    if gia is not None:
        loops = [n for n in gia.body if isinstance(n, ast.For)]
        pre = [unparse(n) for n in gia.body[:gia.body.index(loops[0])]] if loops else []
        want_pre = ['center_objects_list = []', 'track_index_to_predict_selected = []',
                    "selected_type = self.config['object_type']", 'selected_type = [object_type[x] for x in selected_type]']
        assigned = [unparse(t) for n in ast.walk(gia) if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign))
                    for t in (n.targets if isinstance(n, ast.Assign) else [n.target])]
        t3_ok = pre == want_pre and assigned.count('selected_type') == 2 and 'obj_types' not in assigned
        t3_detail = {'statements_before_loop': pre, 'expected': want_pre,
                     'selected_type_assignments': assigned.count('selected_type'),
                     'obj_types_assigned_in_function': 'obj_types' in assigned,
                     'module_level_object_type': [unparse(n) for n in base.body if isinstance(n, ast.Assign)
                                                  and unparse(n.targets[0]) == 'object_type']}
        if len(loops) == 1 and len(loops[0].body) >= 3:
            loop = loops[0]
            b0, b1, b2 = loop.body[:3]
            checks = {
                'loop_header': unparse(loop.target) == 'k' and unparse(loop.iter) == 'range(len(track_index_to_predict))',
                'obj_idx': unparse(b0) == 'obj_idx = track_index_to_predict[k]',
                'validity_branch_first': isinstance(b1, ast.If)
                and unparse(b1.test) == 'obj_trajs_full[obj_idx, current_time_index, -1] == 0'
                and isinstance(b1.body[-1], ast.Continue) and not b1.orelse,
                'type_branch': isinstance(b2, ast.If) and unparse(b2.test) == 'obj_types[obj_idx] not in selected_type'
                and len(b2.body) == 2 and isinstance(b2.body[1], ast.Continue) and not b2.orelse,
                'print_is_type_branch_body': isinstance(b2, ast.If) and isinstance(b2.body[0], ast.Expr)
                and b2.body[0].lineno == site,
                'no_center_after_loop': any(isinstance(n, ast.If) and unparse(n.test) == 'len(center_objects_list) == 0'
                                            for n in gia.body[gia.body.index(loop) + 1:]),
            }
            t2_ok = all(checks.values())
            t2_detail = {'checks': checks, 'lines': {'def': gia.lineno, 'for': loop.lineno, 'validity_if': b1.lineno,
                                                     'type_if': b2.lineno, 'print': site},
                         'source': {n: bl[n - 1].strip() for n in (gia.lineno, loop.lineno, b1.lineno, b2.lineno)
                                    + ((site,) if site else ())}}
    T2 = link(t2_ok, t2_detail, ['base_dataset_provenance.py'])
    T3 = link(t3_ok, t3_detail, ['base_dataset_provenance.py'])

    # T4 configured set
    E = trees['E/run_dynamic_autobot_sample.py']
    el = lines['E/run_dynamic_autobot_sample.py']
    config_assign = [n for n in E.body if isinstance(n, ast.Assign) and unparse(n.targets[0]) == 'CONFIG']
    CONFIG = ast.literal_eval(config_assign[0].value) if len(config_assign) == 1 else None
    read_cfg = json.loads(Path(read_config).read_text(encoding='utf-8'))
    config_attr_assigns = [(k, n.lineno, unparse(n)) for k in ('E/run_dynamic_autobot_sample.py', 'run_full_autobot_h5.py',
                                                                'base_dataset_provenance.py', 'unitraj/datasets/autobot_dataset.py')
                           for n in ast.walk(trees[k]) if isinstance(n, ast.Assign)
                           for t in n.targets for x in ast.walk(t) if isinstance(x, ast.Attribute) and x.attr == 'config']
    config_mutations = [(k, n.lineno, unparse(n)) for k in ('E/run_dynamic_autobot_sample.py', 'run_full_autobot_h5.py')
                        for n in ast.walk(trees[k]) if isinstance(n, (ast.Assign, ast.AugAssign))
                        for t in (n.targets if isinstance(n, ast.Assign) else [n.target])
                        if isinstance(t, ast.Subscript) and 'CONFIG' in unparse(t)]
    guard_e = [i + 1 for i, l in enumerate(el) if 'load_json(read_config) != CONFIG' in l]
    guard_r = [i + 1 for i, l in enumerate(lines['run_full_autobot_h5.py']) if '!= W.CONFIG' in l]
    read_sha_const = [i + 1 for i, l in enumerate(el) if l.startswith('READ_CONFIG_SHA = ') and expected.get('read_config', '') in l]
    t4 = {'E_CONFIG_line': config_assign[0].lineno if config_assign else None,
          'E_CONFIG_object_type': None if CONFIG is None else CONFIG.get('object_type'),
          'read_config_object_type': read_cfg.get('object_type'),
          'read_config_eq_E_CONFIG': read_cfg == CONFIG,
          'runtime_equality_guards': {'E': guard_e, 'run_full_autobot_h5.py': guard_r},
          'E_READ_CONFIG_SHA_line': read_sha_const,
          'config_attribute_assignments': config_attr_assigns, 'CONFIG_subscript_mutations': config_mutations}
    t4_ok = (CONFIG is not None and CONFIG.get('object_type') == ['VEHICLE'] and read_cfg == CONFIG and guard_e
             and guard_r and read_sha_const and rc_ok and config_mutations == []
             and [(k, u) for k, _, u in config_attr_assigns]
             == [('E/run_dynamic_autobot_sample.py', '(ds.config, ds.is_validation, ds.starting_frame) = '
                  '(OmegaConf.create(CONFIG), False, 0)'), ('base_dataset_provenance.py', 'self.config = config')])
    # base `self.config = config` sits in BaseDataset.__init__, which is never called on the writer path (C1)
    T4 = link(t4_ok, t4, ['E/run_dynamic_autobot_sample.py', 'read_config', 'run_full_autobot_h5.py'])

    # T5 obj_types / T6 scene_id binding
    proc = find_def(base, 'process', 'BaseDataset')
    prep = find_def(base, 'preprocess', 'BaseDataset')
    proc_src = [unparse(n) for n in ast.walk(proc) if isinstance(n, ast.Assign)] if proc else []
    calls = [n for n in ast.walk(proc) if isinstance(n, ast.Call) and unparse(n.func) == 'self.get_interested_agents'] if proc else []
    kw = {k.arg: unparse(k.value) for k in calls[0].keywords} if len(calls) == 1 else {}
    prep_src = [unparse(n) for n in ast.walk(prep) if isinstance(n, ast.Expr)] if prep else []
    t5 = {'obj_types': "obj_types = np.array(track_infos['object_type'])" in proc_src,
          'call_keywords': kw, 'single_call': len(calls) == 1,
          'track_type_append': "track_infos['object_type'].append(object_type[v['type']])" in prep_src}
    T5 = link(t5['obj_types'] and t5['track_type_append'] and t5['single_call']
              and kw.get('obj_types') == 'obj_types' and kw.get('scene_id') == 'scene_id'
              and kw.get('track_index_to_predict') == 'track_index_to_predict', t5, ['base_dataset_provenance.py'])
    rl = lines['run_full_autobot_h5.py']
    R = trees['run_full_autobot_h5.py']
    pdc = find_def(base, 'process_data_chunk', 'BaseDataset')
    loop = [n for n in ast.walk(pdc) if isinstance(n, ast.For)] if pdc else []
    loop = [n for n in loop if unparse(n.target) == '(cnt, file_name)']
    loop_body = [unparse(n).splitlines()[0] for n in loop[0].body] if loop else []
    read_before_try = (loop and 'scenario = read_scenario(data_path, mapping, file_name)' in loop_body
                       and any(isinstance(n, ast.Try) for n in loop[0].body)
                       and loop_body.index('scenario = read_scenario(data_path, mapping, file_name)')
                       < [i for i, n in enumerate(loop[0].body) if isinstance(n, ast.Try)][0])
    t6 = {'scene_id_from_info': "scene_id = info['scenario_id']" in proc_src,
          'metadata_into_info': "ret.update(scenario['metadata'])" in prep_src,
          'guard_scenario_id': [i + 1 for i, l in enumerate(rl)
                                if "if str(scenario['metadata']['scenario_id']) != row['scenario_id']:" in l],
          'guard_installed': [i + 1 for i, l in enumerate(rl)
                              if 'base.read_scenario = guarded_reader(native_read, W, rows, counters)' in l],
          'read_scenario_outside_try': bool(read_before_try),
          'provenance_copy_installed_as': [i + 1 for i, l in enumerate(rl)
                                           if "spec_from_file_location('unitraj.datasets.base_dataset'" in l],
          'autobot_imports_relative_base': src['unitraj/datasets/autobot_dataset.py'].splitlines()[0]}
    T6 = link(all([t6['scene_id_from_info'], t6['metadata_into_info'], t6['guard_scenario_id'], t6['guard_installed'],
                   t6['read_scenario_outside_try'], t6['provenance_copy_installed_as'],
                   t6['autobot_imports_relative_base'] == 'from .base_dataset import BaseDataset']), t6,
              ['run_full_autobot_h5.py', 'base_dataset_provenance.py', 'unitraj/datasets/autobot_dataset.py'])

    # C1 single call, no workers
    writer_keys = [k for k, v in files.items() if v[2] == 'writer']
    pdc_calls = [(k, n.lineno, unparse(n)) for k in writer_keys for n in ast.walk(trees[k])
                 if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'process_data_chunk']
    pdc_refs = [(k, n.lineno) for k in writer_keys for n in ast.walk(trees[k])
                if isinstance(n, ast.Attribute) and n.attr == 'process_data_chunk']
    load_data_calls = [(k, n.lineno) for k in writer_keys for n in ast.walk(trees[k])
                       if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'load_data']
    ctor_calls = [(k, n.lineno, unparse(n)) for k in writer_keys for n in ast.walk(trees[k])
                  if isinstance(n, ast.Call) and unparse(n.func) in ('AutoBotDataset', 'BaseDataset', 'base.BaseDataset')]
    nw = find_def(E, 'native_write')
    nw_calls = sorted({unparse(n.func) for n in ast.walk(nw) if isinstance(n, ast.Call)}) if nw else []
    worker_like = [c for c in nw_calls if any(w in c for w in ('subprocess', 'Pool', 'Thread', 'Process', 'fork',
                                                                 'spawn', 'pool', 'executor', 'Popen'))]
    new_line = [i + 1 for i, l in enumerate(el) if 'ds = AutoBotDataset.__new__(AutoBotDataset)' in l]
    c1 = {'process_data_chunk_calls': pdc_calls, 'process_data_chunk_references': pdc_refs,
          'load_data_calls': load_data_calls, 'dataset_constructor_calls': ctor_calls, 'created_with___new__': new_line,
          'native_write_calls': nw_calls, 'native_write_worker_like_calls': worker_like}
    C1 = link(len(pdc_calls) == 1 and pdc_calls[0][0] == 'E/run_dynamic_autobot_sample.py'
              and pdc_calls[0][2] == 'ds.process_data_chunk(0)' and load_data_calls == [('base_dataset_provenance.py', 37)]
              and not ctor_calls and new_line and not worker_like, c1,
              ['E/run_dynamic_autobot_sample.py', 'base_dataset_provenance.py'])
    # C2 serial loop over list(rows)
    tmp_write = [i + 1 for i, l in enumerate(el) if "quota.write_new(work / 'tmp/0.pkl', pickle.dumps((str(scenario_root), mapping, names," in l]
    nw_call = [i + 1 for i, l in enumerate(rl) if 'list(rows), plan[' in l]
    c2 = {'loop': unparse(loop[0]).splitlines()[0] if loop else None, 'loop_line': loop[0].lineno if loop else None,
          'chunk_read': [i + 1 for i, l in enumerate(bl) if "open(os.path.join('tmp', '{}.pkl'.format(worker_index)), 'rb')" in l],
          'tmp_0_written_with_names': tmp_write, 'names_is_list_rows': nw_call}
    C2 = link(len(loop) == 1 and c2['loop'] == 'for (cnt, file_name) in enumerate(data_list):' and c2['chunk_read']
              and tmp_write and nw_call,
              c2, ['base_dataset_provenance.py', 'E/run_dynamic_autobot_sample.py', 'run_full_autobot_h5.py'])
    # C3 one StringIO for both streams around the single native_write call
    withs = [n for n in ast.walk(R) if isinstance(n, ast.With)
             and sorted(unparse(i.context_expr) for i in n.items) == ['contextlib.redirect_stderr(log)', 'contextlib.redirect_stdout(log)']]
    with_body = [unparse(n) for n in withs[0].body] if len(withs) == 1 else []
    stringio = [i + 1 for i, l in enumerate(rl) if l.strip() == 'log = io.StringIO()']
    written = [i + 1 for i, l in enumerate(rl) if "quota.write_new(output / 'native.log', log.getvalue().encode())" in l]
    c3 = {'with_line': withs[0].lineno if len(withs) == 1 else None, 'with_body': with_body,
          'stringio_line': stringio, 'native_log_written_line': written,
          'redirect_blocks': len(withs)}
    C3 = link(len(withs) == 1 and len(with_body) == 1 and with_body[0].startswith('result = W.native_write(')
              and len(stringio) == 1 and len(written) == 1, c3, ['run_full_autobot_h5.py'])

    def closed(ls):
        return 'CLOSED' if all(x['ok'] for x in ls.values()) else 'NOT_CLOSED'

    tl = {'T0_sha_bound': T0, 'T1_unique_print_site': T1, 'T2_branch': T2, 'T3_selected_set': T3,
          'T4_configured_set': T4, 'T5_obj_types': T5, 'T6_scene_id_binding': T6}
    cl = {'T0_sha_bound': T0, 'C1_single_call_no_workers': C1, 'C2_serial_loop': C2, 'C3_one_log_stream': C3,
          'C4_scene_id_binding': T6}
    limitations = [
        {'id': 'L1', 'text': 'Installed third-party packages on the server (metadrive, scenarionet, numpy, torch, h5py, '
                             'scipy, matplotlib, PIL, omegaconf, tqdm ...) were not re-read in this task; only the local '
                             'partial copies listed in the inventory were scanned (metadrive scenario_description.py is '
                             'bound by metadrive_sha256, the others are not).  The proof rests on the provenance-recorded '
                             'executed copy 8eb457b6 (server SHA re-checked in CL v0.82 preflight).'},
        {'id': 'L2', 'text': 'In unitraj_root only base_dataset.py and autobot_dataset.py are SHA-bound (v4 config '
                             'unitraj_source_sha256).  common_utils.py, types.py and utils/{__init__,visualization}.py '
                             'were scanned in local copies of the same upstream commit dea7c744 (inventory '
                             'lf_eq_upstream_lf); their server copies were not hashed in this task or in CL v0.82.'},
        {'id': 'L3', 'text': 'redirect_stdout / redirect_stderr capture Python-level sys.stdout / sys.stderr only; text '
                             'written straight to fd 1/2 (C code, child processes) cannot reach native.log.'},
        {'id': 'L4', 'text': 'autobot_dataset.py 620f04d3 is bound and SHA-checked by run_full_autobot_h5.py L72-74 at '
                             'run time; CL v0.82 preflight did not re-hash it on the server.'},
        {'id': 'L5', 'text': 'The proof gives the meaning of a line (some tracks_to_predict object of that scene, valid at '
                             'current_time_index, whose mapped type is not in the configured set), not which object and '
                             'not which type; no type value or object id is output.'},
    ]
    doc = {'schema': 'cl84-r14-r2-proof-v1', 'status': 'DRAFT_NOT_FROZEN', 'text': TEXT,
           'type_condition_proof': {'status': closed(tl), 'text': TEXT, 'links': tl,
                                    'open_links': [k for k, v in tl.items() if not v['ok']],
                                    'print_site': {'file': 'base_dataset_provenance.py', 'line': site,
                                                   'sha256': next((r['sha256'] for r in inv
                                                                   if r['key'] == 'base_dataset_provenance.py'), None)},
                                    'configured_set': None if CONFIG is None else CONFIG.get('object_type'),
                                    'conclusion': 'a line `%s<sid>` is printed only when, while scene <sid> is processed, '
                                                  'one tracks_to_predict object that is valid at current_time_index has '
                                                  "a mapped type code not in [object_type[x] for x in config['object_type']]"
                                                  " = [object_type['VEHICLE']]; so its raw type is not 'VEHICLE'" % TEXT,
                                    'limitations': ['L1', 'L2', 'L3', 'L4', 'L5']},
           'context_code_proof': {'status': closed(cl), 'links': cl,
                                  'open_links': [k for k, v in cl.items() if not v['ok']],
                                  'note': 'code half of R14-r2 part B; the full-text order half is computed by the rule '
                                          'from the log; native.log lines carry no worker identifier',
                                  'limitations': ['L1', 'L3']},
           'print_site_scan': {'per_file': scan, 'sweep': sweep_out},
           'limitations': limitations, 'inventory': inv,
           'v4_config': {'path': str(V4_CONFIG), 'sha256': V4_CONFIG_SHA} if cfg is not None else None}
    return doc


def main():
    doc = build()
    body = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    digest = hashlib.sha256(body).hexdigest()
    out = Path(__file__).resolve().parent.parent / 'R14_R2_PROOF.json'
    with open(out, 'xb') as h:
        h.write(body)
    print(json.dumps({'written': str(out), 'sha256': digest,
                      'type_condition_proof': doc['type_condition_proof']['status'],
                      'type_open_links': doc['type_condition_proof']['open_links'],
                      'context_code_proof': doc['context_code_proof']['status'],
                      'context_open_links': doc['context_code_proof']['open_links']}))
    return 0 if doc['type_condition_proof']['status'] == doc['context_code_proof']['status'] == 'CLOSED' else 1


if __name__ == '__main__':
    raise SystemExit(main())
