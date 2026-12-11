"""CL v0.83.3: every top-level function / class / assignment of the three tools against v0.83.2 (cl83_2_c2_tools,
SHA-checked): the changed and added sets must be exactly the ones the patch names (prompt §1; D-k, D-l, version and
lines); everything else byte-identical (AST source segment).  Explicitly: deploy_attempt_problems, strict_jsonl,
WRITE_BRANCH and gate byte-identical (prompt §1(b)); the 15 functions taken verbatim from v4 stage C / B still verbatim."""
import ast
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = T5 / 'cl83_2_c2_tools'
OLD_SHA = {'remote_c2_v4_1.py': '98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907',
           'run_c2_v4_1.py': '6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c',
           'poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21'}
EXPECTED = {
    'remote_c2_v4_1.py': {'changed': {'ProcFS', 'companion_first_look', 'user_manager_companion', 'TOOL_VERSION', 'USER_MANAGER_EXES'},
                          'added': {'EXE_STAT_FIELDS'}},
    'run_c2_v4_1.py': {'changed': {'run_mode', 'TOOL_VERSION', 'APPROVALS'},
                       'added': {'top_segments', 'prior_judge', 'prior_version_problems', 'across_versions', 'PRIOR_DIR', 'PRIOR_EV',
                                 'PRIOR_RUNNER', 'PRIOR_ATTEMPT', 'PRIOR_STDIN_SHA', 'PRIOR_LOCAL', 'PRIOR_SAME'}},
    'poll_c2.py': {'changed': set(), 'added': set()}}
MUST_BE_SAME = {'run_c2_v4_1.py': ['deploy_attempt_problems', 'strict_jsonl', 'WRITE_BRANCH', 'gate', 'approval_line', 'attempt_dirs',
                                   'build_payload', 'script_for', 'control_expected'],
                'remote_c2_v4_1.py': ['scan_processes', 'observe', 'deploy', 'main', 'launch', 'decide_c2_v4_1', 'decide_pre_deploy',
                                      'read_items', 'cgroup_path', 'visible_paths', 'hits_of', 'own_chain', 'SD_PAM_HISTORY']}
V4_REUSED = {'remote_stage_c.py': (T5 / 'cl75_driver_v4/stage_c/remote_stage_c.py', ['emit', 'run', 'sha_file', 'stat_tuple', 'sha_stat', 'listing',
                                                                                    'status_rpc', 'isolation_ledger', 'bindings', 'loginctl',
                                                                                    'four_gates', 'stat_fields', 'launch']),
             'remote_stage_b.py': (T5 / 'cl75_driver_v4/stage_b/remote_stage_b.py', ['sha_bytes', 'put'])}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def defs(path):
    """name -> source segment of every top-level def / class / single-name assignment; '__doc__' the module docstring."""
    src = Path(path).read_text(encoding='utf-8')
    tree = ast.parse(src)
    out = {'__doc__': ast.get_docstring(tree, clean=False)}
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            out[n.name] = ast.get_source_segment(src, n)
        elif isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            out[n.targets[0].id] = ast.get_source_segment(src, n)
    return out


def main():
    out, ok = {}, True
    for name, digest in OLD_SHA.items():
        assert sha(OLD / name) == digest, name
        old, new = defs(OLD / name), defs(TOOLS / name)
        doc_changed = old.pop('__doc__') != new.pop('__doc__')
        changed = {k for k in set(old) & set(new) if old[k] != new[k]}
        added, removed = set(new) - set(old), set(old) - set(new)
        same = sorted(set(old) & set(new) - changed)
        must = [k for k in MUST_BE_SAME.get(name, []) if k not in same]
        good = changed == EXPECTED[name]['changed'] and added == EXPECTED[name]['added'] and not removed and not must
        ok &= good
        out[name] = {'ok': good, 'module_docstring_changed': doc_changed, 'changed': sorted(changed), 'added': sorted(added),
                     'removed': sorted(removed), 'must_be_same_but_differ': must, 'unchanged': same, 'unchanged_count': len(same),
                     'file_identical': sha(OLD / name) == sha(TOOLS / name)}
    new = defs(TOOLS / 'remote_c2_v4_1.py')
    for label, (path, names) in V4_REUSED.items():
        old = defs(path)
        differ = [n for n in names if old[n] != new[n]]
        ok &= not differ
        out['v4_verbatim_' + label] = {'ok': not differ, 'names': names, 'differ': differ}
    out['status'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(out, indent=1))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
