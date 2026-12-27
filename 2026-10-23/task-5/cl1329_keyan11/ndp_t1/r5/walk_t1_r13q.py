"""NDPNet T1 walk through the formal entry on invented data (research 11, PC only, 2026-12-22).
Supplement SUPP_FIRST_READ_FIELDS_WOMD_20261222.md section A2, second row: from the formal entry to the end of the
three-seed joint, projection status 'complete' and the registered wording non-empty; a joint-projection failure must
fail acceptance and be reported separately.

Real code on the path (unchanged bytes): ndp_t1/entry30/entry30.py bind -> version, evidence_link (env_link_pc.compare,
bind_pc.compare), training30.bind -> parent30.bind -> receipt_args -> same_pass.k31 -> main.execute (adapter_r3.before,
fixed_history_pc.review, per seed main.scoring with projected.seed, private/accepted, main.joint with projected.joint and
the addendum wording, paper1309.build, joint.json, tables29) -> accept30.Receipt.

Substituted, and only these (data and host boundary, PC build):
  1. main.bind returns 25 invented windows and three invented ledgers (construction copied from check/fixture5b.py,
     itself copied from the original executor's retained107/mini.py) instead of opening the 241 ledgers;
  2. the host: authorization answers, reservation, invented outcomes (source5.background on each window's own S0
     path, the S5 plant recipe), acceptance;
  3. training30._decode returns an invented calibration table of the registered shape instead of decoding the 241
     training files (their digests cannot be matched by invented bytes);
  4. PC build: the code root is a PC build that differs from the p01 package only in the host-built menu28.so (so in
     code.json, FILES.json, dev35.tar.sha256); the four reader pins and bind_pc's package pin are set to that build.
     Checked at start against nl04's FILES.json.
An audit hook records every file opened while main.joint runs; each is checked against the code root's FILES.json.

usage: walk_t1.py <code root> <out folder, must not exist> <result json, must not exist>
Version r2: run01 stopped at the PC-build check on my own wrong key for dev35.tar.sha256 (fixed here).
Version r3: uses the r2 entry set (ndp_t1/r2) whose reader pin is the compact identity; the PC stand-in pins the
PC build compact reader and its code.json file digest; the reviewed manifest bytes are the compact form.
Version r4: run r3_01 ran 10 minutes at full CPU without finishing seed 1 (the original code takes about 17 s per
S5 group on this data); stopped by me.  r4 adds stack dumps every 60 s (<result>.stacks.txt) and per-seed scoring
marks on stdout.  No other change.
Version r5: r4 showed the time goes to policy training (3 policies x 5 outer folds x 5 fits of up to 10,000 steps,
batch 8192, per seed).  r2-r4 forced threads=1 there, copied from the K6 fixture; the formal default is
core.Config() threads=8, so r5 drops that override and the early setup_torch call.  No other change.
Version r5q (quick, NOT the formal walk): r5 needs about 80 s per policy fit, 75 fits per seed.  r5q adds a fifth
substitution, the policy module's own smoke budgets (core.Config budgets=(1, 2, 3)), so the joint projection and the
files the joint opens can be checked in minutes, also on the no-addendum tree.  It keeps main.joint's return and
judges it when joint.json is not written.  r5 (full budgets) is the walk of record.
Version r6q (2026-12-23, ndp_t1/r3/walk_t1_r6q.py): r5q with the entry set r3 (flags31 writes N6_abstain and
S_eligible into the private rows).  Optional fifth argument 'fault': flags31._flags is replaced by a function that
raises, to show that a failure while making the flags leaves the main table and the supplement unchanged (plan
ACCEPTANCE_PLAN_ACTED_FLAGS_20261223.md row P7).  flags31.LOG goes into the result json.  No other change.
Version r7q (2026-12-23, ndp_t1/r4/walk_t1_r7q.py): r6q with the entry set r4 (ndp_t1/r4/entry32: entry32.py, fde33.py,
and r3's accept30.py and flags31.py), plan ACCEPTANCE_PLAN_FDE_20261223.md.  The r3 entry folder is no longer on the
path.  fde33.TEST is set to a dict, so each seed's caught invented inputs are pickled to <result>.fde_capture.pkl for
check_fde33.py.  The optional fifth argument 'fault' now replaces fde33.native by a function that raises (plan row F8);
flags31 runs unchanged.  fde33.LOG goes into the result json.  No other change.
Version r8q (2026-12-23, ndp_t1/r4/walk_t1_r8q.py): r7q with the walk's stand-in host replaced by the 241 original
side's own classes from host241/t1_site.py: Host (reserve-<seed> record before the truth source, accepted-<seed>,
closed-<seed>), SyntheticTruth (the same source5.background recipe the r7q Provider used) and Consumers (primary and
supplement records).  Only the journal's Linux file calls are stood in (PCJournal, same record bytes and chain).  The
main outputs must equal r7q good01 byte for byte; the journal stages are written to the result json.
Version r10q (2026-12-23, ndp_t1/r5/walk_t1_r10q.py): r8q with the entry set r5 (ndp_t1/r5/entry35: entry35.py,
win35.py, and r4's accept30.py, flags31.py, fde33.py) and the original side's progress module (r5/host241/t1_prog35.py)
installed as t1_run r5 installs it, with a timing of 3 steps (241: 200).  win35.TEST is a dict; win35.extract is wrapped
so that, for the first seed, a reduced copy of its inputs (the chosen fits' BASEB slices, the N6 fields of the chosen
alphas, n6 choices and test windows, pos_r, c6_out, per_fold, acted) is pickled to <result>.win_capture.pkl for
test_win35_01.py.  Optional fifth argument 'winfault': win35.extract raises (plan row W5).  Progress lines go to
<result>.progress.jsonl.  The main outputs must equal r8q good01 except the four new fields in actions.jsonl (and the
rows digest in seed.json).
Version r11q: r10q with r5/host241b (t1_prog36: the timing with one discarded warm-up fit).  No other change.
Version r12q: r11q with the entry set r6 (ndp_t1/r5/entry36: entry36.py, seal36.py and r5's modules); seal36.LOG goes
into the result json.  The optional fifth argument is now 'sealfault' (seal36.write_seal raises; plan row S4) and the
win35 capture is always on.  The main outputs must equal r11q good01 outside <out>/early_seal/.
Version r13q (2026-12-24): r12q with the entry set r7 (ndp_t1/r5/entry37: entry37.py, seal37.py and r6's other
modules); 'sealfault' now replaces seal37.write_seal.  No other change.
Exit 0 with RESULT: PASS only when the walk ends and t1_judge accepts the joint projection.
"""
import contextlib, hashlib, json, os, sys, time, traceback
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace as NS

os.environ.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
HERE = Path(__file__).resolve().parent
NDPT1 = HERE.parent
T1 = NDPT1 / "r3"
T5 = NDPT1.parents[1]
PORT = T5 / 'cl1329_keyan11/ndp_s5_port'
NDP = T5 / 'cl1330_keyan10/ndp'
ORIGIN = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin'
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
P01_FILES = PORT / 'nl04/code/FILES.json'
HOST_BUILT = {'code.json', 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256',
              'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/menu28.so'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fixture(k):
    return sha(('fixture-only:' + k).encode())


code_root, out, result_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
assert not out.exists() and not result_path.exists()
RESULT = dict(code_root=str(code_root), started=time.strftime('%Y-%m-%d %H:%M:%S'), stage='start')

# 4. PC build check: differs from the p01 package only in the host-built files.
pc_files = json.loads((code_root / 'FILES.json').read_bytes())
p01_files = json.loads(P01_FILES.read_bytes())
assert set(pc_files) == set(p01_files)
assert {k for k in pc_files if pc_files[k] != p01_files[k]} == HOST_BUILT, 'PC build differs beyond menu28'
PC_CODE_JSON = sha((code_root / 'code.json').read_bytes())
PC_COMPACT = json.dumps(json.loads((code_root / 'code.json').read_bytes()), sort_keys=True, separators=(',', ':')).encode() + b'\n'
PC_READER = sha(PC_COMPACT)
PC_PACKAGE = sha((code_root / 'FILES.json').read_bytes())
RESULT['pc_build'] = dict(reader=PC_READER, code_json=PC_CODE_JSON, package=PC_PACKAGE, differs_from_p01=sorted(HOST_BUILT))

# Audit hook: files opened during main.joint.
PHASE = ['setup']
OPENED = []


def hook(event, args):
    if event in ('open', 'ctypes.dlopen') and PHASE[0] == 'joint' and args and isinstance(args[0], (str, bytes, os.PathLike)):
        p = os.fsdecode(args[0])
        if p not in OPENED:
            OPENED.append(p)


sys.addaudithook(hook)
R4 = NDPT1 / 'r4'
R5 = NDPT1 / 'r5'
sys.path[:0] = [str(R5 / 'entry37'), str(T1), str(NDPT1), str(code_root / ENTRY), str(code_root)]
import numpy as np
import entry37 as t
import bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal37
sys.path.insert(0, str(R5 / 'host241b'))
import t1_prog36
import t1_site as site
import main, policies, source5
from retained107 import independent5 as O
fde33.TEST = {}
win35.TEST = {}
real_extract = win35.extract
seal37.TEST = {}
if len(sys.argv) > 4:
    assert sys.argv[4] == 'sealfault'

    def _raise(*a, **k):
        raise RuntimeError('injected seal failure (walk r13q sealfault mode)')
    seal37.write_seal = _raise
    RESULT['fault_mode'] = 'sealfault'
if True:
    def capture_extract(d, res, fold, repl, W, K9):
        out = real_extract(d, res, fold, repl, W, K9)
        if not CAPTURED:
            pf6 = {x['outer_fold']: x['chosen'] for x in res.per_fold['N6|F0']}
            pfs = {x['outer_fold']: x['chosen'] for x in res.per_fold['S|F0']}
            alphas = sorted({c['alpha'] for c in pf6.values()} | {c['alpha'] for c in pfs.values()})
            CAPTURED.append(dict(
                BASEB={al: {a: np.array(d['BASEB'][al][a]) for a in pf6} for al in alphas},
                F={(a, pf6[a]['alpha']): {k: np.array(v) for k, v in d['fields']('N6', a, pf6[a]['alpha']).items()}
                   for a in pf6},
                n6={a: dict(ch=dict(d['n6'][a]['ch']), te=np.array(d['n6'][a]['te'])) for a in d['n6']},
                pos_r=np.array(d['pos_r']), c6_out=np.array(d['c6_out']),
                per_fold={k: res.per_fold[k] for k in ('N6|F0', 'S|F0')},
                acted={k: np.array(res.acted[k]) for k in ('N6|F0', 'S|F0')},
                fold=np.array(fold), repl=np.array(repl), out=out))
        return out
    win35.extract = capture_extract
CAPTURED = []
for mod in (t, bind_pc, training30, env_link_pc, accept30, t1_judge, flags31, fde33, win35, seal37):
    assert Path(mod.__file__).resolve().parent in (T1, R5 / 'entry37', NDPT1), mod.__name__
assert Path(t1_prog36.__file__).resolve().parent == R5 / 'host241b'
assert Path(main.__file__).resolve() == code_root / ENTRY / 'main.py'
bind_pc.CODE = code_root
bind_pc.CODE_JSON = PC_CODE_JSON
bind_pc.READER = t.READER = training30.READER = env_link_pc.READER = PC_READER
bind_pc.MATCH = dict(bind_pc.MATCH, package=PC_PACKAGE)
import functools
import functools
policies.core.Config = functools.partial(policies.core.Config, budgets=(1, 2, 3))  # r5q substitution 5
pass  # r5: train() calls setup_torch itself
seeds = t.SEEDS

# Configuration and evidence, as the original check_entry_pc.py builds them.
source = (NDP.parent / 'records/numeric_sources_ndp_r2.json').read_bytes()
src = env_link_pc.fields(source)
reader = PC_COMPACT
historical = (NDP.parent / 'records/fixed_output_scope.json').read_bytes()
record = dict(host='241', versions='fixture', precision='fixture', layout='fixture',
              record_sha256=fixture('reader'), record_lines='fixture')
inv = env_link_pc.prepare(source, reader, record)
links = {k: fixture(k) for k in bind_pc.EXTERNAL}
links['numeric_inventory_sha256'] = sha(inv)
env = {s: dict(x['fixed'], gpu=x['producer']['gpu'], host=x['producer']['producer'], layout=x['layout'],
               framework='fixture', record_lines='fixture') for s, x in src['per_seed'].items()}
cfg, _ = bind_pc.fields()
cfg.update(links, training_status={str(s): 'available' for s in seeds}, review_only=False)
pin = main.identity(cfg)
code, header = t.version()
checked = dict(links, reader_manifest_bytes=reader, reader_record=record, source_map_bytes=source,
               source_map_sha256=sha(source), environment=deepcopy(env), closed=fixture('closed'),
               restricted=fixture('restricted'))
proof = dict(reader=code, ledger_refs=cfg['ledgers'], environment=env, k6_receipt=links['positive_control'],
             method='S5', fixed_output=sha(historical), fixed_output_bytes=historical,
             fixed_review=dict(links, source_scope=sha(historical), noise=False, cross_environment_pair=False,
                               same_seed_ledger_window_only=True, config=pin),
             source=cfg['source'], scope='T1', shared_support=cfg['order_sha'], bound_folds=cfg['folds'],
             readback_verified=True, isolation_verified=True, training_status=cfg['training_status'],
             environment_signoff=True, admission_certified=True, source_kind='signed_main')
proj = dict(bind_pc.MATCH, rows=[None] * 107, events=[None] * 24, closed=checked['closed'],
            restricted=checked['restricted'], zero_proven=False, release=False, certified=False)
refs = (code_root / ENTRY / 'train_refs.json').read_bytes()
match = (ORIGIN / 'T1_SOURCE_MATCH.json').read_bytes()
_, files, marker = training30.catalog(refs, match)
admission = dict(source_map_sha256=sha(source), marker_sha256=marker, binding=pin,
                 files=files, profiles={str(s): dict(status='pending') for s in seeds})

# 1. Invented windows and ledgers (fixture5b construction), checkpoints named as the bound ledgers.
rng = np.random.default_rng(771)
ordered = []
for n in range(25):
    key = 'fixture' + str(n)
    fold = O.fold(key)
    m = dict(id=key, slots=list(range(32)), outside=[32], index_number=n, fold=fold, actions=94,
             heading=.2, origin=[4., 7.], context=rng.normal(size=18),
             speed=(.1, 1., 6.)[sum(r['fold'] == fold for r in ordered) % 3] + n / 100,
             history=dict(s0_obj_trajs=np.zeros((32, 21, 39)), s0_obj_trajs_mask=np.ones((32, 21), bool)))
    m['cv'] = np.tile(m['origin'], (30, 1))
    ordered.append(m)
lex = sorted(m['id'] for m in ordered)
for m in ordered:
    m['lexical'] = lex.index(m['id'])
for j, w in enumerate(ordered):
    hist = w['history']
    hist.update(cand_ids=w['outside'], slot_ids=w['slots'],
                cand_obj_trajs=np.zeros((1, 21, 39)), cand_obj_trajs_mask=np.ones((1, 21), bool))
    hist['s0_obj_trajs'][1:, :, 0] = np.arange(1, 32)[:, None]
    hist['cand_obj_trajs'][0, :, 0] = j / 2


class DB:
    name = 'NDPNet'

    def __init__(self, seed):
        self.seed = seed
        self.checkpoint = cfg['ledgers'][str(seed)]['checkpoint']
        self.index = {}
        blob = bytearray()
        for m in ordered:
            a = np.zeros(m['actions'], dtype=source5.ROW)
            start = len(blob) // 2933
            a['ordinal'] = start + np.arange(len(a))
            a['scores'] = rng.random((len(a), 6))
            a['top'] = a['scores'].argmax(1)
            a['xy'] = m['origin'] + (rng.normal(0, .012, (len(a), 6, 1, 2)) + np.array([2., .1])) * source5.U[:, None]
            raw = a.tobytes()
            self.index[m['id']] = start, len(a), None, sha(raw)
            blob.extend(raw)
        self.blob = bytes(blob)

    def window(self, m):
        start, n, _, _ = self.index[m['id']]
        a = np.frombuffer(self.blob[start * 2933:(start + n) * 2933], main.adapter.ROW)
        return list(zip(main.r.menu(m['slots'], m['outside'], main.r.MODELS['NDPNet']), a['xy'], a['scores'], a['top']))


dbs = {s: (DB(s), {}) for s in seeds}
real_bind = main.bind


def fixture_bind(c, stack, fixture=None, *, dense=None):
    assert c is cfg and fixture is None and dense is None
    return ordered, dbs


main.bind = fixture_bind


# 3. Invented calibration table of the registered shape.
def invented_decode(seed, row, fetch):
    ck = row['historical_241']['checkpoint']
    values = np.zeros((10, 30, 2))
    values[:, :, 0] = np.linspace(.01, .3, 30)
    cuts, values = np.linspace(.5, 20., 9), values
    for a in (cuts, values):
        a.setflags(write=False)
    return dict(model='NDPNet', seed=seed, checkpoint=ck, support=tuple([6] * 10), cuts=cuts, values=values)


training30._decode = invented_decode


# 2. Host: r8q uses the 241 original side's own Host, SyntheticTruth and Consumers (host241/t1_site.py).  Only the
# journal's file calls are replaced (PCJournal: same record bytes and chain, plain files, because Windows has no dir_fd
# or O_NOFOLLOW); the captured windows are the invented ones (main.bind is the fixture bind on the PC).
class PCJournal(site.Journal):
    def __init__(self, path, attempt, session):
        self.path, self.attempt, self.session = Path(path), attempt, session
        self.path.mkdir()
        self.chain, self.stages = session, []

    def commit(self, name, body):
        data = site.wire(dict(attempt=self.attempt, session=self.session, previous=self.chain, stage=name, body=body))
        with open(self.path / name, 'xb') as f:
            f.write(data)
        assert (self.path / name).read_bytes() == data
        (self.path / (name + '.done')).mkdir()
        self.chain = site.sha(data)
        self.stages.append(name)
        return self.chain


def forbidden(*a, **k):
    raise AssertionError('forbidden host call')


HOSTLOG = []
capture = dict(ordered=ordered, dbs=dbs)
journal = PCJournal(Path(str(result_path) + '.journal'), 'NDPNet-T1-REHEARSAL-r00', fixture('session'))
host = site.Host(main, cfg, pin, proof, journal, site.SyntheticTruth(capture, source5),
                 lambda stage, **kw: HOSTLOG.append([stage, sorted(kw.items())]))
takers = site.Consumers(journal, lambda stage, **kw: HOSTLOG.append([stage, sorted(kw.items())]))
real_joint = main.joint
JOINT = []


def joint(*a, **k):
    PHASE[0] = 'joint'
    try:
        JOINT.append(real_joint(*a, **k))
        return JOINT[-1]
    finally:
        PHASE[0] = 'after'


main.joint = joint
import faulthandler
STACKS = open(str(result_path) + ".stacks.txt", "w")
faulthandler.dump_traceback_later(60, repeat=True, file=STACKS)
T00 = time.time()
real_scoring = main.scoring


def scoring(*a, **k):
    print("scoring start seed", a[1], round(time.time() - T00, 1), flush=True)
    res = real_scoring(*a, **k)
    print("scoring end seed", a[1], round(time.time() - T00, 1), flush=True)
    return res


main.scoring = scoring
PROG = open(str(result_path) + '.progress.jsonl', 'x', encoding='utf-8')


def prog_log(stage, **kw):
    PROG.write(json.dumps(dict(kw, t=stage, at=round(time.time() - T00, 2)), sort_keys=True, default=str) + '\n')
    PROG.flush()


KERNEL = main.r.fit.__globals__['cl298_core']
progress = t1_prog36.Progress(main, policies, KERNEL, prog_log, timing_steps=3).install()
taken = []
t0 = time.time()
try:
    RESULT['stage'] = 'bind'
    once, state, rec = t.bind(cfg, pin, host, out, reviewed=checked, projection=proj, inventory=inv,
                              admission=admission, train_refs=refs, source_match=match, load_once=forbidden,
                              primary=takers.primary, supplement=takers.supplement)
    RESULT['stage'] = 'handoff'
    handed = once()
    RESULT.update(stage='ended', handoff=handed, consumers=list(takers.taken))
except Exception as e:
    RESULT.update(error=type(e).__name__, error_text=str(e)[:200], trace=traceback.format_exc().splitlines()[-6:])
RESULT['seconds'] = round(time.time() - t0, 1)
RESULT['flags_log'] = [list(x) for x in flags31.LOG]
RESULT['fde_log'] = [list(x) for x in fde33.LOG]
RESULT['win_log'] = [list(map(str, x)) for x in win35.LOG]
RESULT['seal_log'] = [list(map(str, x)) for x in seal37.LOG]
RESULT['seal_called'] = seal37.TEST.get('seal_called')
progress.uninstall()
PROG.close()
RESULT['timing'] = progress.timed
RESULT['restored'] = dict(score_ext=KERNEL.score_ext.__globals__ is vars(KERNEL),
                          rss_check=KERNEL.rss_check.__globals__ is vars(KERNEL), run=policies.run.__module__,
                          scoring=main.scoring is scoring)
with open(str(result_path) + '.win_values.pkl', 'xb') as f:
    import pickle
    pickle.dump(win35.TEST, f)
if CAPTURED:
    with open(str(result_path) + '.win_capture.pkl', 'xb') as f:
        import pickle
        pickle.dump(CAPTURED[0], f)
RESULT['journal_stages'] = list(journal.stages)
RESULT['host_log'] = HOSTLOG
import pickle
with open(str(result_path) + '.fde_capture.pkl', 'xb') as f:
    pickle.dump({s: dict(v, cap=dict(v['cap'], acts={i: dict(Y=a['Y'], kind=a['kind'])
                                                      for i, a in v['cap'].get('acts', {}).items()}))
                 for s, v in fde33.TEST.items()}, f)
joint_doc = None
if (out / 'joint.json').exists():
    joint_doc = json.loads((out / 'joint.json').read_bytes())
    RESULT['gates'] = [g.get('pass') for g in joint_doc.get('gates', [])]
    RESULT['n_passing'] = joint_doc.get('n_passing')
if joint_doc is None and JOINT:
    joint_doc = JOINT[-1]
    RESULT['joint_source'] = 'main.joint return (joint.json not written)'
    RESULT['gates'] = [g.get('pass') for g in joint_doc.get('gates', [])]
    RESULT['n_passing'] = joint_doc.get('n_passing')
ok, lines = t1_judge.judge(joint_doc) if joint_doc is not None else (False, ['JOINT PROJECTION: no joint.json'])
RESULT['judge'] = dict(ok=ok, lines=lines)
# Files opened during the joint, against FILES.json.
listed = []
for p in OPENED:
    q = Path(p)
    try:
        rel = q.resolve().relative_to(code_root).as_posix()
    except ValueError:
        rel = None
    entry = dict(path=rel or p, exists=q.exists())
    if q.exists() and q.is_file():
        entry['sha256'] = sha(q.read_bytes())
    if rel is not None:
        entry['in_FILES'] = rel in pc_files
        entry['digest_matches'] = rel in pc_files and entry.get('sha256') == pc_files[rel]
    listed.append(entry)
RESULT['joint_opened'] = listed
passed = RESULT['stage'] == 'ended' and ok
RESULT['result'] = 'PASS' if passed else 'FAIL'
with result_path.open('x', encoding='utf-8') as f:
    json.dump(RESULT, f, indent=1, sort_keys=True, default=str)
print('stage', RESULT['stage'], '| seconds', RESULT['seconds'], '| error', RESULT.get('error'), RESULT.get('error_text'))
print('gates', RESULT.get('gates'), '| n_passing', RESULT.get('n_passing'))
for line in lines:
    print(line)
inside = [e for e in listed if e['path'] and not os.path.isabs(e['path'])]
print('files opened during the joint: %d inside the code root (%d in FILES.json with matching digest), %d outside'
      % (len(inside), sum(1 for e in inside if e.get('digest_matches')), len(listed) - len(inside)))
print('RESULT:', RESULT['result'])
sys.exit(0 if passed else 1)
