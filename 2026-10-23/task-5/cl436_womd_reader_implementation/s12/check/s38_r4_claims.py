"""CL436: re-derive what gap table r4 and items A to F add beyond S29, S32 and S35 r2. Static and local; nothing runs.

Expectations, written before the run:
G  the governing sentences quoted or relied on are at the cited lines.
B  the chain from identical Top-1 bytes to a tie, step by step.
A  why the stock release builder cannot be used for rehearsal A; protected_roots guards release paths only.
C  what stdout and the release record do and do not carry; the joint's path before its first product; no lock exists.
R  the new and corrected rows of the gap table.
S  the sketch: the claim precedes the first state write, the joint gets the mode, dev33 members are unchanged.
X  every file:line citation of the two drafts names a file that is here and lines inside it. The two UniTraj files are
   only on 241: their cited lines must be in the stored reading r17 (the line after a constructor counts as outside).
Not shown: any failure happening, that the sketch works, real inputs, and whether a cited line says what the prose says
beyond the anchors listed here.

usage: s38_r4_claims.py GAP_TABLE ITEMS        (file names under s12/src)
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
ADD = 'governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
n = failed = 0


def ok(cond, what):
    global n, failed
    n += 1
    failed += not cond
    print(('ok   ' if cond else 'FAIL ') + what)


def lines(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n')


ok(hashlib.sha256(SPEC.read_bytes()).hexdigest() == '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12',
   'G reader spec digest')
ANCHORS = [
    ('G', ADD, 233, '修复后的重跑不进任何判读'), ('G', ADD, 559, '只做一次'), ('G', ADD, 646, '只算一次'),
    ('G', 'SPEC', 38, 'trusted manifests'), ('G', 'SPEC', 61, 'CL176 requires zero positive ties'),
    ('G', 'SPEC', 243, 'failed handoff stops'), ('G', 'SPEC', 456, 'Never promote failed staging'),
    ('G', 'SPEC', 460, 'A stop ends its synthetic case'), ('G', 'SPEC', 503, 'ends the real run'),
    ('G', 'SPEC', 503, 'No resumed seed'), ('G', 'SPEC', 505, 'requires lead disposition'),
    ('B', 'womdr/preflight.py', 131, 'np.argmax(p, axis=-1)'), ('B', 'scorer/ego_scorer.py', 117, 'int(np.argmax(p))'),
    ('B', 'scorer/ego_scorer.py', 118, 'per_mode = [ade(t[m], g, mask)'),
    ('B', 'cl131/scoring.py', 75, 'ES.multimodal_metrics(traj_xy'), ('B', 'cl131/scoring.py', 91, "r['top1_ade']"),
    ('B', 'womdr/scoring.py', 112, "top1_ade=scored['J']"), ('B', 'womdr/seed_main.py', 307, "'top1_ade'"),
    ('B', 'frozen/cl172_analysis.py', 170, 'J[m][0] - J[m][1 + n_occ:]'),
    ('B', 'womdr/wrappers.py', 331, 'flat == flat.max()'), ('B', 'womdr/wrappers.py', 422, 'cl176_positive_tie'),
    ('A', 'standin/cohort.py', 907, "cfg['noise']['_root30']"), ('A', 'standin/cohort.py', 994, "cfg['formal_root']"),
    ('A', 'womdr/release.py', 76, "cfg.get('standin_truth')"), ('A', 'womdr/release.py', 146, 'protected_locations'),
    ('A', 'womdr/preflight.py', 226, "confined(cfg['formal_root'], name)"),
    ('A', 'womdr/receipts.py', 301, "('deviation',)"), ('A', 'standin/harness_supp.py', 278, 'phase_b_s3/ledger_20261008'),
    ('C', 'womdr/entry.py', 60, 'os.makedirs'), ('C', 'womdr/release.py', 139, 'run_root'),
    ('C', 'womdr/joint_main.py', 229, "joint/THRESHOLDS.json"), ('C', 'womdr/joint_main.py', 299, "joint/DONE"),
    ('C', 'womdr/writers.py', 233, "run/STOP.json"), ('C', 'womdr/environment.py', 97, '_free(EVO) < EVO_RESERVE'),
    ('C', 'womdr/environment.py', 36, 'os.stat(EVO).st_dev == os.stat(root).st_dev'),
    ('R', 'womdr/provider.py', 251, 'sys.path.insert(0, code)'), ('R', 'womdr/provider.py', 268, 'sys.path.insert(0'),
    ('R', 'WS', 22, 'sys.path.insert(0,str(UR))'), ('R', 'WS', 24, 'MetaDrive'), ('R', 'WS', 42, 'base_dataset.py'),
    ('R', 'WS', 46, 'def load_data'), ('R', 'WS', 47, 'pass'),
    ('R', 'womdr/provider.py', 266, 'ST.Stage0Dataset(conf'), ('R', 'womdr/provider.py', 339, "ann['sha256']"),
    ('R', 'womdr/provider.py', 365, 'c.get(i, 0) == 1'),
    ('R', 'standin/rehearse_real.py', 339, 'C_digest_mismatch_stops_after_consumed_access'),
    ('R', 'womdr/release.py', 236, "x.get('index_sha256')"), ('R', 'womdr/noise.py', 218, "['index_sha256']"),
    ('R', 'womdr/items18.py', 157, "list(r['context']) + list(r['outside'])"),
    ('R', 'womdr/readings.py', 256, 'F.quoted(448'), ('R', 'womdr/readings.py', 312, 'F.quoted(485'),
    ('R', 'womdr/readings.py', 497, 'F.quoted(482'), ('R', 'womdr/readings.py', 522, 'F.quote(244)'),
    ('R', 'womdr/readings.py', 570, 'F.quote(290)'), ('R', 'womdr/readings.py', 334, "('search', 'retest')"),
    ('R', 'womdr/step1a.py', 182, "integ['integrity_stop'].append"),
    ('R', '../../tests/t33_check11.py', 87, 'Maximum resident set size'),
    ('R', '../../tests/t33_check11.py', 272, "time_file()['peak']"),
    ('R', '../../tests/t33_check.py', 245, "'check_names'"), ('R', '../../tests/t33_check.py', 494, "'STATUS.json' in files"),
    ('R', '../../tests/t33_expect.py', 95, 'HARNESS_ADDED_NAMES'),
]
for tag, rel, k, part in ANCHORS:
    p = {'SPEC': SPEC, 'WS': WS}.get(rel) or (D / rel)
    body = lines(p)
    ok(k <= len(body) and part in body[k - 1], '%s %s:%d %r' % (tag, p.name, k, part[:80]))

womdr = {p.name: '\n'.join(lines(p)) for p in sorted((D / 'womdr').glob('*.py'))}
ok("'stage'" not in '\n'.join(lines(D / 'womdr/entry.py')[71:73]), 'C the entry prints no stage')
ok("'mode'" not in '\n'.join(lines(D / 'womdr/release.py')[249:253]), 'C the release record carries no mode')
ok([k for k, v in womdr.items() if 'protected_roots' in v] == ['release.py'], 'A protected_roots is used by release.py only')
ok(not any('flock' in v or 'fcntl' in v for v in womdr.values()), 'C womdr takes no lock')

want = {x[66:]: x[:64] for x in lines(S / 'stage/dev33.tar.sha256') if len(x) > 66}
for rel in ('entry', 'joint_main', 'release', 'seed_main', 'writers'):
    rel = 'womdr/%s.py' % rel
    ok(hashlib.sha256((D / rel).read_bytes()).hexdigest() == want[rel], 'S dev33 %s unchanged' % rel)
sk = '\n'.join(lines(S / 'src/SKETCH_D_dev33_not_applied_r2.diff'))
a = sk.find('+        claimed = True')
b = sk.find("W.seed_state(seed, 'preflight')", a)
ok(a >= 0 and b > a and b - a < 200, 'S the claim precedes the first state write')
ok('+            st = dict(run_joint(cfg, a.root, a.mode)' in sk and '+        check_mode(root, mode)' in sk,
   'S the joint gets and checks the mode')

r17 = '\n'.join(lines(S / 'records/SSH_r17_unitraj_constructors.txt'))
shown = {}
for name, key in (('base_dataset.py', 'base'), ('autobot_dataset.py', 'autobot')):
    t = re.search(r'== TEXT_BEGIN %s\n(.*?)== TEXT_END %s' % (key, key), r17, re.S).group(1)
    shown[name] = {int(m.group(1)) for m in re.finditer(r'^\s*(\d+)\|(?!<)', t, re.M)}
CITE = re.compile(r'([A-Za-z0-9_./\\]*[A-Za-z0-9_]\.py):(\d[\d, -]*)')
roots = (D / 'womdr', D, S / 'tests', R / 's11/tests', R, T5 / 'cl196_womd_probe_stage0')
for draft in sys.argv[1:3]:
    seen = 0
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
        seen += 1
        if not good:
            print('note unresolved | %s | %s' % (draft, m.group(0)))
            ok(False, 'X %s %s' % (draft, m.group(0)))
    ok(seen > 0, 'X %s: citations examined %d' % (draft, seen))
print('## r4 and items A to F: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
