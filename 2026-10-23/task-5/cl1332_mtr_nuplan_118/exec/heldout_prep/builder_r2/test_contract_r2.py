"""Does the ledger program accept the window list each builder writes?  Runs the real window_list of ledger_4090_r2.py and of the seed-07 program on
rows with exactly the fields each builder's own return statement writes.  Invented ids only.  usage: test_contract_r2.py OUT_DIR  (r1 had the expected count typed wrongly: 285 for 3 x 94 = 282)"""
import ast, hashlib, importlib.util, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
E = HERE.parents[3] / 'cl829_mtr_formal_training_entry/exec'
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True)
FACTS = dict(tracks=40, object_types={}, map_types={}, map_features=1)


def fields(path):
    """Names in the dict(...) that the builder's one() returns for a good window."""
    fn = next(n for n in ast.parse(Path(path).read_text(encoding='utf-8')).body if isinstance(n, ast.FunctionDef) and n.name == 'one')
    good = [n.value for n in ast.walk(fn) if isinstance(n, ast.Return) and not any(k.arg == 'error' for k in n.value.keywords)]
    assert len(good) == 1
    return [k.arg for k in good[0].keywords if k.arg]


def rows(names, bad=None):
    out = []
    for i in range(3):
        full = dict(index=i, window_id='%064x' % (i + 1), input_sha256='a' * 64, history_sha256='b' * 64, bytes=1, members_equal_reference=i != bad,
                    all_equal=i != bad, members_equal_cache=True, rows_equal_cache={}, n_slots=32, n_candidates=2, history_valid=1, seconds=0.1)
        out.append(dict({k: full[k] for k in names}, **FACTS))
    return out


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def ask(ledger, rs, tag):
    p = OUT / (tag + '.jsonl'); p.write_bytes(''.join(json.dumps(r) + '\n' for r in rs).encode())
    job = dict(windows_jsonl=str(p), windows_jsonl_sha256=hashlib.sha256(p.read_bytes()).hexdigest(), windows_total=len(rs), selection='all')
    try:
        return 'ACCEPTED %d' % sum(r['n_actions'] for r in ledger.window_list(job))
    except SystemExit as e:
        return 'REFUSED %s' % e
    except KeyError as e:
        return 'KEYERROR %s' % e


LEDGERS = {'s06': E / 'eval_4090_production_20261212/tools/ledger_4090_r2.py', 's07': E / 'cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py'}
BUILDERS = {'dev': E / 'mtr_dev_input_20261212/tools/build_dev_inputs.py', 'split_r1': E / 'mtr_heldout_prep_20261212/tools/build_inputs_split.py', 'split_r2': HERE / 'build_inputs_split_r2.py'}
ok = n = 0
for ls, lp in LEDGERS.items():
    L = load(lp, 'ledger_' + ls)
    for case, builder, bad, want in (('delivered dev builder is accepted', 'dev', None, 'ACCEPTED %d' % (3 * (1 + 31 * (1 + 2)))), ('old split builder fails', 'split_r1', None, "KEYERROR 'all_equal'"),
                                     ('new split builder is accepted', 'split_r2', None, 'ACCEPTED %d' % (3 * (1 + 31 * (1 + 2)))), ('one window with other members is refused', 'split_r2', 1, 'REFUSED')):
        got = ask(L, rows(fields(BUILDERS[builder]), bad), '%s_%s_%s' % (ls, builder, bad))
        good = got.startswith(want); n += 1; ok += good
        print('%s %s %s: %s' % ('PASS' if good else 'FAIL', ls, case, got))
print('CONTRACT %s %d/%d' % ('PASS' if ok == n else 'FAIL', ok, n))
sys.exit(0 if ok == n else 1)
