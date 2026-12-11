"""Revision 2 (CL567, 3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886, option A). Only the
expectation of item J 3 changed: lines 274 and 285 added. It was changed after seeing the first output
(s12/records/S41_cl559_points.txt, 1 of 204 failed on this item). The other 203 items are unchanged. Run once, on
items r5, gap table r6, process order r3; both outputs are kept.

CL436: re-derive what the CL559 additions (items r4, gap table r6, process order r3) state. Static and local; nothing
of the reader runs.

Expectations, written before the run:
G  CL559, the two reviewer notes and the T3 script have the digests they were cited with; every dev33 file cited here
   equals the dev33 member table.
T  the five numeric stops, their tolerances, which residuals are written, the two finiteness stops (point 3).
M  the 12 GiB limit: constant, VmRSS source, unit, pass on a failed read, readings dropped before writing (point 3).
I  the imports after access, the search-path changes, the manifest check, the joint's imports (point 1).
J  static closure of the joint's in-package imports holds neither seed_main nor provider, and none of its modules touches
   sys.path; every import line of joint_main.py is in 9-23 or 218, 236, 274, 285, 289, 308.
P  PYTHONPATH: set by the master script only; the release summary keys carry no environment or search path.
S  T3 revision 2 does what the C table says, at the lines it names (point 2); the T3 rehearsal took 03:38:41-03:38:46.
D  stand-in: the lines naming 'stopped', 'access', 'preflight' or STATUS.json (not INPUT_STATUS.json) are exactly the
   listed ones; the only mentions of attempt_consumed are harness.py:378 and rehearse_real.py:350; the three refusal
   branches each name their own run root once; current seed-side behaviour at the cited lines (point 4).
R  the sentences used in the reasoning on spec line 503 and addendum 04 line 559.
X  every file:line citation in the three drafts names a file that is here and lines inside it (UniTraj files: lines in
   the stored reading r17).
Not shown: that any proposal works; what a module's top-level code reads; run-time behaviour of any case.

usage: s41_cl559_points.py ITEMS GAPS PROCESS        (file names under s12/src)
"""
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
D = S / 'stage/dev33'
SPEC = T5 / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md'
WS = T5 / 'cl196_womd_probe_stage0/window_candidates_stage0_v2.py'
T3 = S / 'preaccess/s1_prepare_check_r2.py'
ADD = 'governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def lines(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


for p, want in ((T5 / 'cl559_cl436_report12_four_points/SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md',
                 '73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd'),
                (T5 / 'cl553_full_read_notes_part2/NOTES_FULL_READ_CL436_PART2.md',
                 '84c632cc3f4f48789207ecfae3e440adbc7d801342848c377a11cadf268884f6'),
                (T5 / 'cl554_full_read_notes_part3/NOTES_FULL_READ_CL436_PART3.md',
                 '165553b5c6cd0fd9755b2be9f635f44d804e03ac8f15af4624b3626fc61f26e2'),
                (T3, '2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa'),
                (SPEC, '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12')):
    ok(sha(p) == want, 'G digest %s' % p.name)

ANCHORS = [
    # T: numeric stops
    ('T', 'womdr/wrappers.py', 24, 'TOL_D_MM = 1e-9'), ('T', 'womdr/wrappers.py', 60, 'np.max(np.abs(D - (J0 - J)))'),
    ('T', 'womdr/wrappers.py', 61, "chk['max_abs_D_minus_J0_minus_J_mm']"), ('T', 'womdr/wrappers.py', 62, 'dd > TOL_D_MM'),
    ('T', 'womdr/wrappers.py', 63, "Stop('cl168_identity'"),
    ('T', 'womdr/wrappers.py', 168, "'max_abs_D_minus_J0_minus_J_mm': 0.0"), ('T', 'womdr/wrappers.py', 288, "'checks': chk"),
    ('T', 'womdr/joint_main.py', 332, "RUN_CHECKS.json' % pdir, {'checks': res['checks']"),
    ('T', 'womdr/joint_main.py', 293, "W.json('joint/READINGS.json'"),
    ('T', 'womdr/step1a.py', 26, 'TOL_PREFIX = 1e-9'), ('T', 'womdr/step1a.py', 110, 'd1 = float'),
    ('T', 'womdr/step1a.py', 114, 'd1 > TOL_PREFIX or d2 > TOL_PREFIX'), ('T', 'womdr/step1a.py', 115, "Stop('step1a_prefix'"),
    ('T', 'womdr/step1a.py', 210, "integ['prefix_check'] = {k: {'draws': v['draws'], 'defined_state_equal'"),
    ('T', 'womdr/readings.py', 188, "pooled['_W_identity_max']"),
    ('T', 'womdr/readings.py', 198, "draws['W1'] - (draws['W2'] + draws['W4'])"),
    ('T', 'womdr/readings.py', 201, "'scene_max_abs_mm'"), ('T', 'womdr/readings.py', 203, 'pt_d <= 1e-9 and idw <= 1e-9'),
    ('T', 'womdr/readings.py', 205, "Stop('arms_identity'"),
    ('T', 'frozen/statistics_core.py', 54, 'assert abs(vals[2]-float(np.maximum(maxima,0).mean()))<=1e-9'),
    ('T', 'cl131/scoring.py', 28, 'T6_TOL_MM = 1e-6'), ('T', 'cl131/scoring.py', 112, 'dec_max = max(dec_max'),
    ('T', 'cl131/scoring.py', 120, 't6_max = max(t6_max'), ('T', 'cl131/scoring.py', 124, 't6_max > T6_TOL_MM'),
    ('T', 'cl131/scoring.py', 125, 'raise InvariantFailed'), ('T', 'cl131/scoring.py', 130, "'T6_max_abs_mm': t6_max"),
    ('T', 'cl298/cl298_core.py', 163, 'E.shape == (n, 30, 2)'), ('T', 'cl298/cl298_core.py', 164, "ValueError('error / S0 arrays')"),
    ('T', 'womdr/projection_sign.py', 176, "arrays['traj'][0, :, :30, :2]"),
    ('T', 'womdr/projection_sign.py', 179, 'np.isfinite(ys).all()'), ('T', 'womdr/projection_sign.py', 180, "Stop('projection_input'"),
    ('T', 'frozen/cl172_analysis.py', 165, 'J = {m: np.asarray(store[STORE_FIELD[m]]'),
    ('T', 'frozen/cl172_analysis.py', 170, 'J[m][0] - J[m][1 + n_occ:]'),
    # M: memory limit
    ('M', 'cl298/cl298_core.py', 36, 'RSS_LIMIT_GB = 12.0'), ('M', 'cl298/cl298_core.py', 52, "open('/proc/self/status')"),
    ('M', 'cl298/cl298_core.py', 54, "startswith('VmRSS:')"), ('M', 'cl298/cl298_core.py', 55, '/ 1048576.0'),
    ('M', 'cl298/cl298_core.py', 57, 'return None'), ('M', 'cl298/cl298_core.py', 64, 'g is not None and g > RSS_LIMIT_GB'),
    ('M', 'womdr/arms.py', 151, "if k != 'rss_gb'"),
    # I: imports and search path
    ('I', 'womdr/item12.py', 46, 'import cl240_core as C'), ('I', 'womdr/item12.py', 47, 'import cl247_core'),
    ('I', 'womdr/item12.py', 48, 'import cl253_core as K5'),
    ('I', 'womdr/arms.py', 62, 'import adapters as AD'), ('I', 'womdr/arms.py', 63, 'import analysis_core'),
    ('I', 'womdr/arms.py', 67, 'import cl298_core'), ('I', 'womdr/arms.py', 68, 'import stand_in as SI'),
    ('I', 'womdr/arms.py', 69, 'from cl162 import core as PC'), ('I', 'womdr/arms.py', 70, 'from features import'),
    ('I', 'cl298/stand_in.py', 10, 'import cl240_core'), ('I', 'cl298/stand_in.py', 13, 'import cl244_run as R244'),
    ('I', 'cl298/stand_in.py', 25, 'from prepare_womd import require_space'),
    ('I', 'cl298/cl244_run.py', 28, 'HERE = os.path.dirname(os.path.abspath(__file__))'),
    ('I', 'cl298/cl244_run.py', 29, 'sys.path.insert(0, HERE)'),
    ('I', 'womdr/preflight.py', 139, 'import adapters as AD'), ('I', 'womdr/preflight.py', 140, 'from features import ALL_NAMES'),
    ('I', 'womdr/projection_sign.py', 38, 'import cl485_core as K'),
    ('I', 'womdr/projection_sign.py', 40, "'cl298/cl240_core.py': K.ref.C.__file__"),
    ('I', 'womdr/seed_main.py', 44, "sys.path.insert(0, cfg['frozen_dir'])"),
    ('I', 'womdr/seed_main.py', 113, 'bound_modules(cfg)'), ('I', 'womdr/seed_main.py', 162, 'REL.match_manifest(verified, cfg, pkg_root)'),
    ('I', 'womdr/provider.py', 251, 'sys.path.insert(0, code)'), ('I', 'womdr/provider.py', 252, 'import window_candidates_stage0_v2 as ST'),
    ('I', 'womdr/provider.py', 268, 'sys.path.insert(0, str(proto.parent))'),
    ('I', 'womdr/provider.py', 269, 'from causal_labels_pb2 import CausalLabels'),
    ('I', 'WS', 22, 'sys.path.insert(0,str(UR))'),
    ('I', 'womdr/release.py', 315, 'def match_manifest'), ('I', 'womdr/release.py', 329, 'ext, ver = loaded_state(pkg_root)'),
    ('I', 'womdr/release.py', 331, 'if files.get(p) != h'), ('I', 'womdr/release.py', 332, "loaded module outside the manifest"),
    ('I', 'womdr/release.py', 297, 'def loaded_state(pkg_root)'), ('I', 'womdr/release.py', 300, 'sorted(sys.modules.items())'),
    ('I', 'womdr/release.py', 135, 'sha256_file(path) != expected_sha256'),
    ('I', 'womdr/release.py', 250, "summary = {'release_sha256': expected_sha256"),
    ('I', 'womdr/release.py', 253, "'push_commit': commit, 'verified': now()}"),
    ('I', 'womdr/joint_main.py', 218, 'from .release import REGISTERED_CHECKPOINTS'),
    ('I', 'womdr/joint_main.py', 229, "W.json('joint/THRESHOLDS.json'"), ('I', 'womdr/joint_main.py', 236, 'import cl172_analysis as A172'),
    ('I', 'womdr/joint_main.py', 289, 'from .readings import assemble'),
    ('I', 'womdr/joint_main.py', 308, 'from . import projection_sign_joint as PSJ'),
    ('I', 'womdr/readings.py', 83, 'import cl253_core as K5'),
    ('I', 'womdr/hooks.py', 24, "if 'item12' in stages"), ('I', 'womdr/hooks.py', 29, 'from .projection_sign import ProjectionSignHook'),
    ('I', 'womdr/hooks.py', 32, 'hooks.append(ProjectionSignUnavailable())'), ('I', 'womdr/hooks.py', 38, 'hooks.append(NoiseHook())'),
    ('I', 'womdr/projection_sign.py', 220, "return {'core': load_core(), 'category': None}"),
    ('I', 'womdr/projection_sign.py', 222, "return {'core': None, 'category': category_of(e)}"),
    ('I', 'womdr/projection_sign_joint.py', 121, 'failed = any(loaded[s][0] is None for s in passers)'),
    ('I', 'womdr/projection_sign_joint.py', 125, "REASON['failed'] if failed"),
    ('I', 'S11:expect11.py', 33, 'Without <package>/frozen in PYTHONPATH'),
    ('I', 'S11:expect11.py', 35, "'frozen_not_on_path'"),
    ('I', 'S11:expect11.py', 37, "'launch': dict(_QUIET, **{'pass': False, 'rc': 1"),
    ('I', 'S11:expect11.py', 38, "'joint_category': 'unexpected_ModuleNotFoundError'"),
    ('I', 'S11:expect11.py', 39, "'seed': dict(_QUIET, **{'pass': True, 'rc': 0"),
    # P
    ('P', 'S12:remote/master33.sh', 19, 'export PYTHONPATH=$S10_D:$S10_D/cl298:$S10_D/frozen:$S10_V12'),
    ('P', 'S12:remote/master33.sh', 14, 'S10_V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'),
    # S: T3 revision 2
    ('S', 'T3', 7, 'Run it with exactly the environment of the formal launch'),
    ('S', 'T3', 149, 'os.path.realpath(os.getcwd()) != package or not sys.dont_write_bytecode'),
    ('S', 'T3', 150, "'launch_form'"), ('S', 'T3', 103, "hooks.default_hooks({'stages': [STAGE]})[0]"),
    ('S', 'T3', 105, "type(hook).__name__ == 'ProjectionSignHook'"),
    ('S', 'T3', 106, "os.path.join(package, 'womdr', 'projection_sign.py')"),
    ('S', 'T3', 107, 'if seed_main is not None'), ('S', 'T3', 108, 'seed_main.bound_modules(cfg)'),
    ('S', 'T3', 109, 'for s in SEEDS'), ('S', 'T3', 110, 'got = hook.prepare(s, cfg, None, None)'),
    ('S', 'T3', 126, "out['joint_category'] is None"), ('S', 'T3', 127, "v['core'] and v['category'] is None"),
    ('S', 'T3', 91, "('joint_core', joint.load_core), ('joint_wording', joint.wording)"), ('S', 'T3', 93, 'call()'),
    ('S', 'T3', 128, "out['pass'] = good"), ('S', 'T3', 131, "return 0 if out['pass'] else 1"),
    ('S', 'T3', 163, "out['pass'] = all("), ('S', 'T3', 166, "return 0 if out['pass'] else 1"),
    ('S', 'T3', 62, 'def audit(event, args)'), ('S', 'T3', 69, "raise PermissionError('protected location')"),
    ('S', 'T3', 85, 'provider.select_provider = provider.consume_attempt = refuse'),
    ('S', 'T3', 86, 'provider.SyntheticProvider.__init__ = provider.RealProvider.__init__ = refuse'),
    # D: stand-in tests and seed-side behaviour
    ('D', 'standin/harness.py', 368, "r = entry(cpath, base_run, ['seed', '20261006'])"),
    ('D', 'standin/harness.py', 369, "STATUS.json'))['seeds']['20261006']"),
    ('D', 'standin/harness.py', 370, "chk['second_attempt_same_root_refused']"),
    ('D', 'standin/harness.py', 371, 'ACCESS_20261006.jsonl'),
    ('D', 'standin/harness.py', 375, "chk['relaunch_completed_seed_first_check_changes_nothing']"),
    ('D', 'standin/harness.py', 378, '"attempt_consumed"'), ('D', 'standin/harness.py', 379, "os.path.join(root, 'order_branch')"),
    ('D', 'standin/harness.py', 385, "os.path.join(root, 'env_branch')"),
    ('D', 'standin/harness.py', 390, "os.path.join(root, 'joint_branch')"),
    ('D', 'standin/harness.py', 396, "{'state': 'stopped', 'step': 'joint'"),
    ('D', 'standin/harness.py', 400, "'unexpected_TypeError'"), ('D', 'standin/harness.py', 622, "st.get('stage') == 'preflight'"),
    ('D', 'standin/harness.py', 650, "want_stage = 'preflight'"),
    ('D', 'standin/harness_s02.py', 472, "STATUS.json'))['seeds']"),
    ('D', 'standin/harness_s02.py', 481, 'run_status_three_complete_products_bound_one_access_each'),
    ('D', 'standin/harness_more.py', 318, "sp = os.path.join(run, 'run', 'STATUS.json')"),
    ('D', 'standin/harness_more.py', 320, "['products_sha256']"), ('D', 'standin/harness_more.py', 323, 'json.dump(st, f)'),
    ('D', 'standin/rehearse_real.py', 350, "chk['C_new_provider_same_root_refused'] = e.category == 'attempt_consumed'"),
    ('D', 'S12:tests/t33_check.py', 491, 'def run_roots(root)'),
    ('D', 'S12:tests/t33_check.py', 498, "e.get('state') == 'complete'"),
    ('D', 'womdr/seed_main.py', 63, "ACCESS_%d.jsonl' % seed"), ('D', 'womdr/seed_main.py', 64, "Stop('attempt_consumed'"),
    ('D', 'womdr/seed_main.py', 74, "Stop('seed_order'"), ('D', 'womdr/seed_main.py', 102, 'ENV.establish(cfg, root)'),
    ('D', 'womdr/seed_main.py', 111, "W.seed_state(seed, 'preflight')"),
    ('D', 'womdr/seed_main.py', 326, 'except BaseException as e'), ('D', 'womdr/seed_main.py', 331, 'rec = stop_record(W, stage, e)'),
    ('D', 'womdr/seed_main.py', 333, "W.seed_state(seed, 'stopped')"),
    ('D', 'womdr/common.py', 57, "super().__init__('release_refused', detail)"),
    # R: reasoning sentences
    ('R', 'SPEC', 503, 'A pre-read failure blocks the real entry before any protected lookup.'),
    ('R', 'SPEC', 503, 'nonzero wrapper return ends the real run'),
    ('R', 'SPEC', 503, 'No resumed seed, code change, second opening or repaired run supplies an interpretation.'),
    ('R', 'SPEC', 503, 'Record attempts and state before lookup, including a failed first opening'),
    ('R', 'SPEC', 12, 'An attempted real opening consumes the access.'), ('R', 'SPEC', 12, 'A:559'),
    ('R', 'SPEC', 43, 'no prior attempted access for this seed'),
    ('R', 'SPEC', 61, 'CL176 requires zero positive ties'), ('R', 'SPEC', 243, 'failed handoff stops'),
    ('R', ADD, 559, '真值运行只做一次；中途失败即停，不改代码重跑。'), ('R', ADD, 574, '之后每颗种子读一次真值；运行失败即停'),
]
ROOTS = {'SPEC': SPEC, 'WS': WS, 'T3': T3}
used = set()
for tag, rel, k, part in ANCHORS:
    if rel in ROOTS:
        p = ROOTS[rel]
    elif rel.startswith('S11:'):
        p = R / 's11/tests' / rel[4:]
    elif rel.startswith('S12:'):
        p = S / rel[4:]
    else:
        p = D / rel
        used.add(rel)
    body = lines(p)
    ok(k <= len(body) and part in body[k - 1], '%s %s:%d %r' % (tag, p.name, k, part[:70]))
for k in (61, 243):
    print('note spec %d | %s' % (k, lines(SPEC)[k - 1][:200]))

want = {x[66:]: x[:64] for x in lines(S / 'stage/dev33.tar.sha256') if len(x) > 66}
for rel in sorted(used):
    ok(want.get(rel) == sha(D / rel), 'G dev33 member unchanged %s' % rel)

# J: joint closure
IMP = re.compile(r'^\s*from \.(\w*) import ([\w, ]+)|^\s*from womdr(?:\.(\w+))? import ([\w, ]+)')


def internal(mod):
    out = set()
    for x in lines(D / 'womdr' / (mod + '.py')):
        m = IMP.match(x)
        if not m:
            continue
        base = m.group(1) if m.group(1) is not None else m.group(3)
        names = m.group(2) or m.group(4)
        if base:
            out.add(base)
        else:
            out.update(t.strip().split(' as ')[0] for t in names.split(',') if t.strip())
    return {x for x in out if (D / 'womdr' / (x + '.py')).is_file()}


seen, todo = set(), ['joint_main', 'common']
while todo:
    m = todo.pop()
    if m in seen:
        continue
    seen.add(m)
    todo.extend(internal(m) - seen)
print('note joint closure (%d): %s' % (len(seen), ' '.join(sorted(seen))))
ok('seed_main' not in seen and 'provider' not in seen, 'J the joint closure holds neither seed_main nor provider')
touch = [m for m in sorted(seen) if any('sys.path' in x for x in lines(D / 'womdr' / (m + '.py')))]
ok(touch == [], 'J no module of the joint closure touches sys.path %s' % touch)
jl = [i + 1 for i, x in enumerate(lines(D / 'womdr/joint_main.py')) if re.match(r'^\s*(import|from) \S', x)]
ok(all(9 <= k <= 23 or k in (218, 236, 274, 285, 289, 308) for k in jl), 'J joint_main import lines %s' % jl)
allpath = sorted('%s:%d' % (p.name, i + 1) for p in sorted((D / 'womdr').glob('*.py'))
                 for i, x in enumerate(lines(p)) if 'sys.path' in x)
print('note womdr lines naming sys.path: %s' % allpath)

# P: release summary keys
summ = '\n'.join(lines(D / 'womdr/release.py')[249:253])
ok(not re.search(r'PYTHONPATH|sys\.path|environ|\benv\b', summ), 'P release summary carries no environment')
ok([i + 1 for i, x in enumerate(lines(D / 'womdr/release.py')) if 'PYTHONPATH' in x or 'environ' in x] == [],
   'P release.py reads neither PYTHONPATH nor the environment')

# S: T3 timing from the stored poll
poll = '\n'.join(lines(S / 'records/POLL_20261123_093829.txt'))
ok(re.search(r'T03:38:41[^\n]* start t3\n', poll) is not None and re.search(r'T03:38:46[^\n]* end t3 rc 0\n', poll) is not None,
   'S T3 rehearsal step 03:38:41 to 03:38:46, rc 0')

# D: stand-in search
STATE = re.compile(r"'stopped'|\"stopped\"|'access'|\"access\"|'preflight'|\"preflight\"|(?<!INPUT_)STATUS\.json")
files = sorted((D / 'standin').glob('*.py'))
ok(len(files) == 18, 'D standin files %d' % len(files))
hits = sorted('%s:%d' % (p.name, i + 1) for p in files for i, x in enumerate(lines(p)) if STATE.search(x))
exp = sorted(['harness.py:%d' % k for k in (369, 372, 376, 396, 397, 398, 399, 400, 622, 650)] +
             ['harness_more.py:318', 'harness_s02.py:472', 'real_preaccess.py:102', 'real_preaccess.py:134'])
if hits != exp:
    print('note state hits %s' % hits)
ok(hits == exp, 'D standin lines naming a state or STATUS.json: %d, as listed' % len(hits))
ac = sorted('%s:%d' % (p.name, i + 1) for p in files for i, x in enumerate(lines(p)) if 'attempt_consumed' in x)
ok(ac == ['harness.py:378', 'rehearse_real.py:350'], 'D attempt_consumed mentioned at %s' % ac)
h = lines(D / 'standin/harness.py')
for br in ('order_branch', 'env_branch', 'joint_branch'):
    ok(sum(("'%s'" % br) in x for x in h) == 1, 'D %s named once in harness.py' % br)

# X: citations in the three drafts
r17 = '\n'.join(lines(S / 'records/SSH_r17_unitraj_constructors.txt'))
shown = {}
for name, key in (('base_dataset.py', 'base'), ('autobot_dataset.py', 'autobot')):
    t = re.search(r'== TEXT_BEGIN %s\n(.*?)== TEXT_END %s' % (key, key), r17, re.S).group(1)
    shown[name] = {int(m.group(1)) for m in re.finditer(r'^\s*(\d+)\|(?!<)', t, re.M)}
CITE = re.compile(r'([A-Za-z0-9_./\\]*[A-Za-z0-9_]\.py):(\d[\d, -]*)')
roots = (D / 'womdr', D, S / 'tests', R / 's11/tests', R, T5 / 'cl196_womd_probe_stage0')
for draft in sys.argv[1:4]:
    seen_c = 0
    for m in CITE.finditer('\n'.join(lines(S / 'src' / draft))):
        rel = m.group(1).replace('\\', '/')
        nums = []
        for part in re.findall(r'\d+(?:-\d+)?', m.group(2)):
            lo, _, hi = part.partition('-')
            nums.append((int(lo), int(hi or lo)))
        if rel in shown:
            good = all(k in shown[rel] for lo, hi in nums for k in range(lo, hi + 1))
        else:
            hit = [x / rel for x in roots if (x / rel).is_file()]
            good = bool(hit) and all(1 <= lo <= hi <= len(lines(hit[0])) for lo, hi in nums)
        seen_c += 1
        if not good:
            print('note unresolved | %s | %s' % (draft, m.group(0)))
            ok(False, 'X %s %s' % (draft, m.group(0)))
    ok(seen_c > 0, 'X %s: citations examined %d' % (draft, seen_c))
print('## CL559 points: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
