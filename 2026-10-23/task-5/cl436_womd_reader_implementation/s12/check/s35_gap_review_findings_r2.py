"""CL436: re-derive from dev33 every gap-review finding that gap table r3 adopts. Static, plus two pure functions of release.

Expectations, written before the run:
B  the blocker: the handler writes a state for any stop, the order check included; seed 1 looks only at itself; nothing
   else is written by run_seed before line 111, so "write nothing before the first state" cannot touch ACCESS or RELEASE.
W  why a wide retry is not safe or enough: RELEASE is exclusive, the later seeds compare it, inputs are per seed, ACCESS
   exists before its content, a failed directory fsync is swallowed, the state write is a shared read-modify-write.
J  the joint: exclusive outputs, late addendum and imports, the tie stop, and what a rerun on a copy would take.
L  label-free conditions not checked before access; inputs reopened after it.
C  what the manifest does not see.
S  silent or external endings.
Not shown: any failure happening, real inputs, external native code, whether the proposed change works.
"""
import importlib
import pathlib
import re
import sys

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[1]
D = S / 'stage/dev33'
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def text(rel):
    return (D / rel).read_text(encoding='utf-8')


def lines(rel, a, b):
    return '\n'.join(text(rel).split('\n')[a - 1:b])


def body(rel, name):
    t = text(rel)
    i = t.index('def %s(' % name)
    j = t.find('\ndef ', i + 1)
    return t[i:] if j < 0 else t[i:j]


ANCHORS = '''B|womdr/seed_main.py|64|raise Stop('attempt_consumed'
B|womdr/seed_main.py|72|for s in SEEDS[:SEEDS.index(seed)]
B|womdr/seed_main.py|110|check_seed_order(root, seed)
B|womdr/seed_main.py|111|W.seed_state(seed, 'preflight')
B|womdr/seed_main.py|327|e.category == 'attempt_consumed'
B|womdr/seed_main.py|333|W.seed_state(seed, 'stopped')
B|womdr/entry.py|73|'category': (st.get('stop') or {}).get('category')
B|standin/harness.py|382|so.get('category') == 'seed_order'
B|governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md|559|中途失败即停
B|governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md|574|运行失败即停
W|womdr/seed_main.py|82|W.json('run/RELEASE.json'
W|womdr/seed_main.py|90|if any(old.get(k) != rec.get(k) for k in keys)
W|womdr/seed_main.py|124|cfg['ledgers'][str(seed)]
W|womdr/seed_main.py|169|W.seed_state(seed, 'access')
W|womdr/seed_main.py|324|W.seed_state(seed, 'complete'
W|womdr/provider.py|48|os.O_CREAT
W|womdr/provider.py|54|os.write(fd
W|womdr/provider.py|65|pass
W|womdr/writers.py|155|rel + '.tmp'
W|womdr/writers.py|134|raise Stop('writer_exists'
J|womdr/joint_main.py|229|W.json('joint/THRESHOLDS.json'
J|womdr/joint_main.py|236|import cl172_analysis
J|womdr/joint_main.py|249|r176 = WR.cl176_run
J|womdr/joint_main.py|290|out = assemble(cfg, root
J|womdr/readings.py|83|import cl253_core as K5
J|womdr/readings.py|101|F = Frozen(cfg['addendum'])
J|womdr/wrappers.py|332|return int(hit[0]), int(len(hit))
J|womdr/wrappers.py|361|if t > 1
J|womdr/wrappers.py|422|raise Stop('cl176_positive_tie'
J|standin/harness.py|552|shutil.copytree(run, d
L|womdr/seed_main.py|115|IN.read_jsonl
L|womdr/seed_main.py|116|IN.check_sha
L|womdr/seed_main.py|227|[:n_occ]
L|womdr/seed_main.py|236|cv = SG.cv_ade
L|womdr/census.py|20|len(ctx) != int(r['context_occupancy'])
L|scorer/reference_predictors.py|26|p.shape != (21, 2)
L|scorer/reference_predictors.py|31|if not v[20]
L|womdr/inputs.py|95|check_sha(p, row['sha256'], 'ledger shard')
C|womdr/release.py|135|sha256_file(path) != expected_sha256
C|womdr/release.py|242|code_manifest = ident['final_code_freeze']
C|womdr/release.py|270|out[prefix] = cfg[1]
C|womdr/release.py|291|('.py', '.md', '.json')
C|womdr/release.py|254|rel.get('locators'), rel.get('annotations')
C|womdr/provider.py|292|pickle.loads(raw)
C|cl298/analysis_core.py|3|from concurrent.futures import
C|frozen/statistics_core.py|54|assert
C|womdr/entry.py|69|run_joint(cfg, a.root)
S|womdr/hooks.py|31|except Exception
S|womdr/projection_sign.py|251|pass
S|womdr/projection_sign_joint.py|183|pass
S|womdr/provider.py|229|self._prepare()
S|womdr/provider.py|73|return SyntheticProvider(cfg['standin_truth'], run_dir)'''
for row in ANCHORS.split('\n'):
    tag, rel, line, part = row.split('|', 3)
    ok(part in lines(rel, int(line), int(line)), '%s %s:%s %r' % (tag, rel, line, part[:80]))

before = lines('womdr/seed_main.py', 99, 110)
ok(not re.search(r'\bW\.|record_release|consume_attempt', before), 'B run_seed lines 99-110 write nothing themselves')
env = text('womdr/environment.py')
ok(not re.search(r"open\([^)\n]*['\"][wax]b?\+?['\"]|makedirs|\bW\.", env), 'B environment.py writes nothing')
ok(not re.search(r"open\([^)\n]*['\"][wax]b?\+?['\"]|makedirs", lines('womdr/release.py', 129, 255)),
   'B verify_release writes nothing')
users = sorted(p.name for p in (D / 'womdr').glob('*.py') if "cfg['addendum']" in p.read_text(encoding='utf-8'))
ok(users == ['readings.py'], 'J the configured addendum file is opened only in the joint reading %r' % users)
root_files = sorted(set(re.findall(r"os\.path\.join\((?:self\.)?root, '(\w+)'", text('womdr/joint_main.py'))))
ok(root_files == ['run', 'seed'] and "'RELEASE.json'" not in text('womdr/joint_main.py'),
   'J a joint on a copy takes STATUS and the seed products, not RELEASE %r' % root_files)
pf = body('womdr/preflight.py', 'check_cache_superset')
ok('[20]' not in pf and '(21' not in pf and '21,' not in pf, 'L check_cache_superset has no 21-frame or frame-20 check')
ctx = sorted(p.name for p in (D / 'womdr').glob('*.py') if 'context_occupancy' in p.read_text(encoding='utf-8'))
ok(ctx == ['census.py'], 'L context_occupancy is never compared with the slot count %r' % ctx)
womdr = '\n'.join(p.read_text(encoding='utf-8') for p in sorted((D / 'womdr').glob('*.py')))
ok(not re.search(r'^\s*(import|from) signal\b|SIGHUP|SIGTERM', womdr, re.M), 'S no signal handling in womdr')

sys.path.insert(0, str(D))
REL = importlib.import_module('womdr.release')
h = 'a' * 64
a = {'cache': {'dir': 'x', 'index_sha256': h}, 'real': {'stage0_code': 'p', 'unitraj_root': 'q'}, 'folds': ['one', h]}
b = {'cache': {'dir': 'y', 'index_sha256': 'b' * 64}, 'real': {'stage0_code': 'r', 'unitraj_root': 's'}, 'folds': ['two', h]}
ok(REL.cfg_inputs(a) == REL.cfg_inputs(b), 'C a changed cache digest field, native code path and pair path are all unseen')
print('## gap-review findings re-derived: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
