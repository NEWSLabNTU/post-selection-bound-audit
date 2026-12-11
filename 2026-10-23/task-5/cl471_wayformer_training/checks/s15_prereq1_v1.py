"""CL528 R2 prerequisite 1: does any frozen or delivered file hold the moved paths, or a digest derived from them, as a fixed value?

Scope (rule 13): an explicit list of files, each opened by name, no directory walk:
  - the files that this task's SHA256SUMS_CL471_*.txt name (= what was delivered), those lists, and the top-level *.md of the task directory;
  - the fixtures fetched by name from this task's directory on 142 (frozen g0001, configs, gates, state, AutoBot reference);
  - the package's own chain: daemon v3.2, make_frozen, make_config v2, the checker, the 13 entry files;
  - the dispatches of this task, by the paths the user gave.
Judged (three items):
  A  no string literal of the chain's code (docstrings apart) names an old write location;
  B  every gate-config field that names one is replaced by the checker for a formal run (its expected_fields), so it fixes nothing;
  C  no file of the list gives a binding_config_sha256 of a formal run.  Values found are listed with their file.
Listed, not judged: every other line that names an old write location, by file.
Not compared: files outside the list, in particular the registered plan that RULINGS_2026-11-21_2026 cites by an abbreviated path (cl443...)."""
import ast
import collections
import hashlib
import json
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
TASK5 = H.parent
OLD = re.compile(r'/home/thsxw/wf_train/(frozen|configs|control|logs|daemon_state)|wf_train/(frozen|configs|control)\b')
FX = H / 'records/s11_fixtures/home/thsxw/wf_train'

files = set()
lists = sorted(H.glob('SHA256SUMS_CL471_*.txt'))
for lst in lists:
    files.add(lst)
    for m in re.finditer(r'^[0-9a-f]{64} [ *](\S.*?)\s*$', lst.read_text(encoding='utf-8', errors='replace'), re.M):
        rel = m.group(1).replace('\\', '/')
        if rel.startswith('../') or re.match(r'^([A-Za-z]:|/)', rel):
            print('OUTSIDE_LIST not opened %s' % rel)
            continue
        p = H / rel
        if p.is_file():
            files.add(p)
        else:
            print('LISTED absent %s' % rel)
files.update(H.glob('*.md'))
for path in re.findall(r'^(?:SAME|NOPIN) [0-9a-f]{64} /home/thsxw/wf_train/(\S+)', (H / 'records/s11_unpack_1.txt').read_text(encoding='utf-8'), re.M):
    files.add(FX / path)
CHAIN = ['remote/formal_daemon_v3_2.py', 'remote/make_frozen.py', 'remote/make_config_v2.py', 'remote/launch_preconditions_v1.py']
CHAIN += ['entry/' + n for n in ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py',
                                 'entry_ledger.py', 'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py',
                                 'train_entry.py')]
files.update(H / c for c in CHAIN)
NAMED = ['cl498_cl471_daemon_v3/PROMPT_CL471_SUPPLEMENT_05_precondition_daemon_v3.md',
         'cl503_cl471_s05_gate/PROMPT_CL471_SUPPLEMENT_06_v3_1_logs_on_tmp3.md',
         'cl508_cl471_s06_gate/GATE_CL471_S06_AND_RULINGS.md',
         'cl522_cl471_home_alarm/RULING_CL471_HOME_ALARM.md',
         'cl528_cl471_hold_and_move/RULING_CL471_HOLD_AND_MOVE.md',
         'cl534_server_first_and_three_rulings/RULING_CL471_SERVER_FIRST.md',
         'cl536_rulings_0025/RULING_CL471_JUDGE_RERUN.md',
         'cl539_rulings_0054/RULING_CL471_REHEARSAL_RERUN.md']
files.update(TASK5 / n for n in NAMED)

bad = []


def item(name, ok, seen):
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:1500]))
    if not ok:
        bad.append(name)


hits = []
for rel in CHAIN:
    tree = ast.parse((H / rel).read_text(encoding='utf-8'))
    docs = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body and isinstance(node.body[0], ast.Expr) \
                and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str):
            docs.add(id(node.body[0].value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs and OLD.search(node.value):
            hits.append('%s:%d' % (rel, node.lineno))
item('A the chain fixes no old write location', not hits, 'files=%d hits=%s' % (len(CHAIN), hits))

replaced = set()
for node in ast.walk(ast.parse((H / 'remote/launch_preconditions_v1.py').read_text(encoding='utf-8'))):
    if isinstance(node, ast.FunctionDef) and node.name == 'expected_fields':
        for c in ast.walk(node):
            if isinstance(c, ast.Call) and getattr(c.func, 'attr', None) == 'update' and c.args and isinstance(c.args[0], ast.Dict):
                replaced |= {k.value for k in c.args[0].keys}
gate = json.loads((FX / 'configs/gate2b_s1_pin.json').read_text(encoding='utf-8'))['fields']
naming = sorted(k for k, v in gate.items() if OLD.search(json.dumps(v)))
item('B gate-config fields with old paths are replaced for a formal run', set(naming) <= replaced, 'naming=%s not_replaced=%s' % (naming, sorted(set(naming) - replaced)))

found, lines_by_file = [], collections.Counter()
read = skipped = 0
for p in sorted(files, key=str):
    if not p.is_file() or p.stat().st_size > 20 << 20:
        skipped += 1
        print('NOT_READ %s' % p.name)
        continue
    read += 1
    text = p.read_bytes().decode('utf-8', 'replace')
    name = str(p.relative_to(TASK5)).replace('\\', '/')
    for n, line in enumerate(text.splitlines(), 1):
        if OLD.search(line):
            lines_by_file[name] += 1
        for m in re.finditer(r'binding_config_sha256\W{1,12}([0-9a-f]{64})', line):
            found.append((name, n, m.group(1)))
formal = [f for f in found if 's09_path_trace' not in f[0]]
for f in found:
    print('BINDING_VALUE %s:%d %s' % f)
item('C no binding digest of a formal run in any listed file', not formal,
     'values=%d; all of them in the stand-in path trace=%s' % (len(found), len(found) - len(formal) == len(found)))
for name, n in sorted(lines_by_file.items()):
    print('NAMES_OLD_PATH %4d %s' % (n, name))
print('LISTED_FILES read=%d skipped=%d lists=%d naming_files=%d naming_lines=%d' % (read, skipped, len(lists), len(lines_by_file), sum(lines_by_file.values())))
print('LIST_SHA256 %s' % hashlib.sha256('\n'.join(sorted(str(p) for p in files)).encode()).hexdigest())
print('FILE_LIST_BEGIN')
for p in sorted(files, key=str):
    print('FILE %s' % str(p.relative_to(TASK5)).replace('\\', '/'))
print('FILE_LIST_END')
print('PREREQ1 items=3 differences=%d %s' % (len(bad), bad))
raise SystemExit(1 if bad else 0)
