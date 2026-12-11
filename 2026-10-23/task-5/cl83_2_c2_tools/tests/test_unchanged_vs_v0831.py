"""CL v0.83.2: every top-level function / class of the three tools against v0.83.1 (cl83_1_c2_tools, SHA-checked):
the changed and added sets must be exactly the ones the patch names; everything else byte-identical (AST source
segment).  Also: the 15 functions v0.83.1 took verbatim from v4 stage C / B are still verbatim."""
import ast
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = T5 / 'cl83_1_c2_tools'
OLD_SHA = {'remote_c2_v4_1.py': '0946bd5c7c534b27ad19ce072d46fd1d582c64e1d5f93225d0c835ef41792c44',
           'run_c2_v4_1.py': 'd32b5a68cf70290b6e0d609fdc60f09476f4972282e6be62c0726200d63d1e0b',
           'poll_c2.py': '08bd66276f4fda1ad1845dda73e834e8c4a2aa19dbedf6168e0029f7e2c95224'}
EXPECTED = {
    'remote_c2_v4_1.py': {'changed': {'ProcFS', 'scan_processes', 'observe', 'deploy'},
                          'added': {'read_items', 'cgroup_path', 'companion_first_look', 'user_manager_companion'}},
    'run_c2_v4_1.py': {'changed': {'main'}, 'added': {'approval_line', 'attempt_dirs', 'strict_jsonl', 'deploy_attempt_problems', 'gate', 'run_mode'}},
    'poll_c2.py': {'changed': {'launch_record'}, 'added': set()}}
V4_REUSED = {'remote_stage_c.py': (T5 / 'cl75_driver_v4/stage_c/remote_stage_c.py', ['emit', 'run', 'sha_file', 'stat_tuple', 'sha_stat', 'listing',
                                                                                    'status_rpc', 'isolation_ledger', 'bindings', 'loginctl',
                                                                                    'four_gates', 'stat_fields', 'launch']),
             'remote_stage_b.py': (T5 / 'cl75_driver_v4/stage_b/remote_stage_b.py', ['sha_bytes', 'put'])}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def defs(path):
    src = Path(path).read_text(encoding='utf-8')
    return {n.name: ast.get_source_segment(src, n) for n in ast.parse(src).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}


def main():
    out, ok = {}, True
    for name, digest in OLD_SHA.items():
        assert sha(OLD / name) == digest, name
        old, new = defs(OLD / name), defs(TOOLS / name)
        changed = {k for k in set(old) & set(new) if old[k] != new[k]}
        added, removed = set(new) - set(old), set(old) - set(new)
        same = sorted(set(old) & set(new) - changed)
        good = changed == EXPECTED[name]['changed'] and added == EXPECTED[name]['added'] and not removed
        ok &= good
        out[name] = {'ok': good, 'changed': sorted(changed), 'added': sorted(added), 'removed': sorted(removed),
                     'unchanged': same, 'unchanged_count': len(same)}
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
