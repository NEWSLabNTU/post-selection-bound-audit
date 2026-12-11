"""CL436: re-derive, from the files, every review finding (workflow wf_961812c4-951, records A04_review_*) that the next
draft revision will use. Static and local; nothing of the reader runs. Written before the run; expected failed 0.

Groups (finding keys in brackets):
J  the joint changes the search path through frozen/cl172_analysis.py; no module of the 14-module womdr closure imports
   cl172_analysis; the joint's static closure imports no cl162 (c_imports00, c_env_release_s100, consistency02)
P  five of the named late imports are loaded in preflight through adapters (c_imports01, c_env_release_s101, consistency03)
S  search-path changes before the late seed imports: scorer_dir, frozen_dir, cl172_analysis, four real-mode directories
   (c_imports02, c_env_release_s102, consistency10)
M  the manifest check hashes the whole tree; the loaded-module check is one-way; system files are skipped
   (c_imports03, c_imports06, c_env_release_s105, consistency05)
W  womdr.wrappers is first loaded in the seed only at noise.py:432; readings.py:83 runs before joint_main.py:308
   (c_imports04, c_imports05, consistency13)
E  T3's protected/allowed sets and launch-form check; environment.py requirements; release-derived protected locations;
   recorded_by_seed; annotation existence check before the access record (c_imports07, c_env_release_s103/104/106-109)
N  numeric stops beyond the five; which residuals are written; bit-identical checks; finiteness gates; arm gains;
   memory bound per correction 01; S1 core checks (rehearsal_a00-a08, consistency00/01)
D  tests and reasoning: N7, line 460, wrapper word, addendum section 8, spec line 7, refusal cases, STATUS reads,
   receipts cohorts, STOP.json exclusivity, manifest-stage release refusal (tests_d00-d12, consistency04/08/12)
X  draft statements the findings point at (process order three kinds, R5d wording, A prerequisites, R13a paths)
Not shown: run-time behaviour; that the proposals work.
"""
import ast
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
D = S / 'stage/dev33'
FILES = {
    'SPEC': T5 / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
    'ADD': D / 'governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md',
    'WS': T5 / 'cl196_womd_probe_stage0/window_candidates_stage0_v2.py',
    'T3': S / 'preaccess/s1_prepare_check_r2.py',
    'COR': R / 'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md',
    'AMD': S / 'src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md',
    'ITEMS': S / 'src/SECTION_12_ITEMS_A_TO_F_r5.md',
    'GAPS': S / 'src/SECTION_RELEASE_GAPS_r6.md',
    'PROC': S / 'src/SECTION_PROCESS_ORDER_r3.md',
    'S27': S / 'check/s27_process_table_evidence.py',
    'T33': S / 'tests/t33_check.py',
    'M33': S / 'remote/master33.sh',
    'CL554': T5 / 'cl554_full_read_notes_part3/NOTES_FULL_READ_CL436_PART3.md',
}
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


for k, want in (('ITEMS', '0824a02ec7bd9d54a3e2878e043b6361e24193af3fa3f85b309894b06424f328'),
                ('GAPS', 'edc6cf928e0b7ef01de11c0d21895a2bd318ec21192f17845a1ae0e2aa7e1c3d'),
                ('PROC', 'b28ac4efa80497c20622cd6be1800d4eb84149cce97cca5ebb42a03a6bf0c26c'),
                ('T3', '2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa'),
                ('SPEC', '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'),
                ('CL554', '165553b5c6cd0fd9755b2be9f635f44d804e03ac8f15af4624b3626fc61f26e2')):
    ok(sha(FILES[k]) == want, 'G digest %s' % FILES[k].name)

A = [
    # J
    ('J', 'frozen/cl172_analysis.py', 24, 'HERE = os.path.dirname(os.path.abspath(__file__))'),
    ('J', 'frozen/cl172_analysis.py', 25, 'sys.path.insert(0, HERE)'),
    ('J', 'womdr/joint_main.py', 236, 'import cl172_analysis as A172'),
    ('J', 'womdr/joint_main.py', 229, "W.json('joint/THRESHOLDS.json'"),
    ('J', 'womdr/readings.py', 83, 'import cl253_core as K5'),
    ('J', 'womdr/projection_sign_joint.py', 170, 'K, words = load_core(), wording()'),
    ('J', 'T3', 88, 'from womdr import joint_main'),
    ('J', 'CL554', 39, '访问后导入包外的 `cl162`'), ('J', 'CL554', 41, 'joint 进程一处也不经过'),
    # P
    ('P', 'womdr/preflight.py', 139, 'import adapters as AD'), ('P', 'womdr/preflight.py', 140, 'from features import ALL_NAMES'),
    ('P', 'cl298/adapters.py', 14, 'from cl162 import core as PC, features_v1 as FV'),
    ('P', 'cl298/adapters.py', 15, 'import cl240_core as C'), ('P', 'cl298/adapters.py', 16, 'import cl243_core as P'),
    ('P', 'cl298/adapters.py', 17, 'import cl244_core as Q'), ('P', 'cl298/adapters.py', 19, 'from features import ('),
    ('P', 'womdr/seed_main.py', 131, 'PF.check_features(cfg, seed, cache, metas'),
    ('P', 'womdr/seed_main.py', 136, 'extra = {h.name: h.prepare(seed, cfg, cache, metas) for h in hooks}'),
    ('P', 'womdr/arms.py', 65, 'import cl243_core as P'), ('P', 'womdr/arms.py', 69, 'from cl162 import core as PC'),
    # S
    ('S', 'womdr/seed_main.py', 43, "ES = SCORING.load_ego_scorer(cfg['scorer_dir'])"),
    ('S', 'womdr/seed_main.py', 44, "sys.path.insert(0, cfg['frozen_dir'])"),
    ('S', 'womdr/seed_main.py', 113, 'bound_modules(cfg)'),
    ('S', 'cl131/scoring.py', 36, 'if directory not in sys.path:'), ('S', 'cl131/scoring.py', 37, 'sys.path.insert(0, directory)'),
    ('S', 'frozen/statistics_core.py', 4, 'import cl172_analysis as ADD'),
    ('S', 'WS', 22, 'sys.path.insert(0,str(UR))'), ('S', 'WS', 24, "sys.path.insert(0,'/home/thsxw/cl133/src/MetaDrive')"),
    ('S', 'womdr/provider.py', 251, 'sys.path.insert(0, code)'), ('S', 'womdr/provider.py', 268, 'sys.path.insert(0, str(proto.parent))'),
    ('S', 'womdr/seed_main.py', 168, 'prov = select_provider(mode, cfg'),
    ('S', 'cl298/cl244_run.py', 29, 'sys.path.insert(0, HERE)'),
    ('S', 'standin/dev_spine.py', 22, "'scorer_dir': os.path.join(code, 'scorer')"),
    ('S', 'M33', 19, 'export PYTHONPATH=$S10_D:$S10_D/cl298:$S10_D/frozen:$S10_V12'),
    # M
    ('M', 'womdr/release.py', 291, "if f.endswith(('.py', '.md', '.json')):"),
    ('M', 'womdr/release.py', 323, 'tree = code_tree(pkg_root)'),
    ('M', 'womdr/release.py', 327, 'if {k: v for k, v in files.items() if not os.path.isabs(k)} != tree:'),
    ('M', 'womdr/release.py', 328, "raise ReleaseRefused('deployed code tree differs from the final code manifest')"),
    ('M', 'womdr/release.py', 330, 'for p, h in ext.items():'), ('M', 'womdr/release.py', 331, 'if files.get(p) != h:'),
    ('M', 'womdr/release.py', 279, "if os.sep + 'site-packages' + os.sep in f or os.sep + 'dist-packages' + os.sep in f:"),
    ('M', 'womdr/release.py', 304, 'if _system_file(f):'),
    ('M', 'womdr/release.py', 310, 'if not rf.startswith(os.path.realpath(pkg_root) + os.sep):'),
    ('M', 'womdr/entry.py', 61, 'pkg_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))'),
    ('M', 'WS', 27, 'env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet'),
    # W
    ('W', 'womdr/noise.py', 363, "agg['search'][key] = search_stats(D, R, P, Sg, Wl, AL, H, Hbar, n, u32,"),
    ('W', 'womdr/noise.py', 422, 'from .writers import addendum_cell'), ('W', 'womdr/noise.py', 432, 'from .wrappers import spearman168'),
    ('W', 'womdr/entry.py', 68, 'from .joint_main import run_joint'),
    ('W', 'womdr/readings.py', 82, 'def state(point, b, delta):'), ('W', 'womdr/readings.py', 250, 'st = state(pt, b95, delta_w)'),
    ('W', 'womdr/joint_main.py', 290, 'out = assemble(cfg, root, final, passers, complete, agg, results'),
    ('W', 'womdr/joint_main.py', 297, 'projection_sign_reading(W, P, final, passers)'),
    ('W', 'womdr/joint_main.py', 308, 'from . import projection_sign_joint as PSJ'),
    ('W', 'womdr/joint_main.py', 215, 'if len(passers) >= 2 else None'),
    # E
    ('E', 'T3', 7, 'Run it with exactly the environment of the formal launch'),
    ('E', 'T3', 52, "protected = [real(p) for p in cfg.get('protected_roots') or []]"),
    ('E', 'T3', 54, "protected.append(real(cfg['standin_truth'][0]))"),
    ('E', 'T3', 55, 'allowed = [package, real(config), real(__file__), real(sys.prefix)'),
    ('E', 'T3', 70, 'if not any(inside(path, r) for r in allowed):'),
    ('E', 'T3', 147, 'if digest != a.config_sha:'),
    ('E', 'T3', 149, 'os.path.realpath(os.getcwd()) != package or not sys.dont_write_bytecode'),
    ('E', 'T3', 153, "argv = [sys.executable, '-B', os.path.abspath(__file__)"),
    ('E', 'T3', 156, 'p = subprocess.run(argv, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=600)'),
    ('E', 'womdr/environment.py', 20, "THREAD_VARS = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')"),
    ('E', 'womdr/environment.py', 67, "if any(os.environ.get(v) != '1' for v in THREAD_VARS):"),
    ('E', 'womdr/environment.py', 69, "if os.environ.get('CUDA_VISIBLE_DEVICES', None) != '':"),
    ('E', 'womdr/environment.py', 83, 'if not tmp or not _inside(tmp, task_root) or not os.path.isdir(tmp):'),
    ('E', 'womdr/environment.py', 88, "if not sys.dont_write_bytecode or os.environ.get('PYTHONDONTWRITEBYTECODE') != '1':"),
    ('E', 'womdr/environment.py', 76, "if int(cfg.get('workers', 1)) != 1:"),
    ('E', 'womdr/release.py', 78, "for v in (rel.get('locators') or {}).values():"),
    ('E', 'womdr/release.py', 83, "prot.append(os.path.dirname(ann['path']))"),
    ('E', 'womdr/provider.py', 245, 'ann = self.verified._annotations or {}'),
    ('E', 'womdr/provider.py', 246, "proto = Path(str(ann.get('proto_dir'))) / 'causal_labels_pb2.py'"),
    ('E', 'womdr/provider.py', 247, "if not proto.is_file() or not os.path.isfile(str(ann.get('path'))):"),
    ('E', 'womdr/provider.py', 229, 'self._dataset, self._labels_cls = self._prepare()'),
    ('E', 'womdr/provider.py', 282, "consume_attempt(self.run_dir, seed, {'provider': 'real'"),
    ('E', 'WS', 28, "assert hashlib.sha256((sn/'common_utils.py').read_bytes()).hexdigest()"),
    ('E', 'WS', 42, "(UR/'unitraj/datasets/base_dataset.py').read_bytes()"),
    ('E', 'womdr/seed_main.py', 82, "W.json('run/RELEASE.json', dict(rec, recorded_by_seed=seed), 'KL')"),
    ('E', 'womdr/entry.py', 69, 'st = dict(run_joint(cfg, a.root), step='),
    ('E', 'AMD', 37, 'At least two passers; NA when a component is NA, suppressed or failed'),
    ('E', 'AMD', 40, 'Unequal donor digests or any exception give a failed state for this analysis.'),
    ('E', 'governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md', 190,
     "A failure of this addendum's computation does not stop the host's registered endpoints."),
    # N
    ('N', 'womdr/wrappers.py', 22, 'TOL_RECON = 1e-9'), ('N', 'womdr/wrappers.py', 23, 'TOL_SELF_RHO = 1e-12'),
    ('N', 'womdr/wrappers.py', 59, 'J0 = float(J[int(s0[0])])'), ('N', 'womdr/wrappers.py', 60, 'dd = float(np.max(np.abs(D - (J0 - J))))'),
    ('N', 'womdr/wrappers.py', 93, 'if dh > TOL_RECON or dj > TOL_RECON:'),
    ('N', 'womdr/wrappers.py', 94, "raise Stop('cl168_reconciliation', 'H / J(S0) differs from windows table')"),
    ('N', 'womdr/wrappers.py', 98, 'if dg > TOL_RECON:'),
    ('N', 'womdr/wrappers.py', 99, "raise Stop('cl168_reconciliation', 'Hdel differs from windows table')"),
    ('N', 'womdr/wrappers.py', 279, 'recon = reconcile168(rows, S, T, mode)'),
    ('N', 'womdr/wrappers.py', 281, "raise Stop('cl168_reconciliation', 'rc 3')"),
    ('N', 'womdr/wrappers.py', 288, "'checks': chk, 'recon': recon"),
    ('N', 'womdr/wrappers.py', 300, "'abs_diff': d, 'ok': d <= TOL_RECON"),
    ('N', 'womdr/wrappers.py', 416, "chk['identity'] = max(chk['identity'], abs(sum(terms[t]"),
    ('N', 'womdr/wrappers.py', 465, "ok = all(v['abs_diff'] <= TOL_RECON for v in rec.values())"),
    ('N', 'womdr/wrappers.py', 467, "chk['identity'] <= TOL_RECON and chk['max_abs_dR2_vs_B7'] <= TOL_RECON"),
    ('N', 'womdr/wrappers.py', 474, "raise Stop('cl176_reconciliation', 'rc 3')"),
    ('N', 'womdr/wrappers.py', 475, "'checks': chk, 'recon': rec}"),
    ('N', 'womdr/joint_main.py', 253, "write_stage(W, 'pair/%d_%d_cl176' % (a, b), r176"),
    ('N', 'womdr/joint_main.py', 332, "W.json('%s/RUN_CHECKS.json' % pdir, {'checks': res['checks'], 'reconciliation': res['recon'],"),
    ('N', 'womdr/joint_main.py', 237, 'for a, b in PAIRS:'),
    ('N', 'womdr/joint_main.py', 119, "float(r['J_top1_mm']), float(r['D_mm'])"),
    ('N', 'womdr/scoring.py', 55, 'if abs(math.fsum(p.tolist()) - 1.0) > 1e-6:'),
    ('N', 'womdr/scoring.py', 56, "raise Stop('ledger_values', 'stored probabilities do not sum to one')"),
    ('N', 'womdr/scoring.py', 98, "return dict(L_w=L, n_occ=n_occ, H_w_mm=float(w['H_w_mm'])"),
    ('N', 'womdr/step1a.py', 112, "'max_abs_ratio_diff': d1, 'max_abs_numerator_diff': d2"),
    ('N', 'womdr/step1a.py', 140, 'src = [A for A in others if A in passers] if B in passers else []'),
    ('N', 'womdr/step1a.py', 151, "integ['prefix_check']['%d->%d' % (A, B)] = compare_prefix("),
    ('N', 'womdr/step1a.py', 206, 'if n <= SUPPRESS_AT:'),
    ('N', 'womdr/step1a.py', 210, "integ['prefix_check'] = {k: {'draws': v['draws'], 'defined_state_equal'"),
    ('N', 'womdr/common.py', 34, 'SUPPRESS_AT = 4'),
    ('N', 'womdr/joint_main.py', 281, "W.json('joint/INTEGRITY.json', dict(integrity, **thresholds_check), 'GLK')"),
    ('N', 'womdr/readings.py', 107, 'pool_ok = npass >= 2 and not small'),
    ('N', 'cl131/scoring.py', 99, 'D = J0 - J'),
    ('N', 'cl131/scoring.py', 112, "dec_max = max(dec_max, abs(D[j] - (row['R_geom_mm'] + row['R_switch_mm'])))"),
    ('N', 'cl131/scoring.py', 130, "'T6_max_abs_mm': t6_max"),
    ('N', 'womdr/seed_main.py', 297, "['window_id', 'L_w', 'n_occ', 'H_w_mm', 'J_S0_mm', 'max_G_del_mm', 'best_swap']"),
    ('N', 'womdr/writers.py', 45, 'FORBIDDEN_FIELD = re.compile(r\'(^|_)(gt|truth|mask|masks|traj|trajs|xy|residual'),
    ('N', 'womdr/writers.py', 200, 'repr(float(x)) if isinstance(x, (float, np.floating))'),
    ('N', 'womdr/provider.py', 157, 'if not self.has_gt[i] or g.shape != (30, 2) or not np.isfinite(g).all():'),
    ('N', 'womdr/provider.py', 158, "raise Stop('native_path', 'native target missing or not finite')"),
    ('N', 'womdr/provider.py', 322, 'if not np.isfinite(gt).all():'),
    ('N', 'womdr/seed_main.py', 175, 'if v.shape != (30,) or v.dtype != np.bool_:'),
    ('N', 'womdr/seed_main.py', 180, 'if gt is None or np.asarray(gt).shape != (30, 2):'),
    ('N', 'womdr/arms.py', 107, 'E = Y0 - y'), ('N', 'womdr/arms.py', 114, 'workers=1'),
    ('N', 'cl298/cl244_core.py', 19, '1000.0 * (np.linalg.norm(e, axis=-1).mean(axis=-1) - np.linalg.norm(e - c, axis=-1)'),
    ('N', 'cl298/cl298_core.py', 174, 'Gc = Q.corr_gain(E, Etil)'),
    ('N', 'cl298/cl298_core.py', 258, "with mp.get_context('fork').Pool(int(workers)) as pool:"),
    ('N', 'womdr/readings.py', 177, "defs = {'W4': ('N6_F0_total_mm', 'C_eval_minus_S0_mm')"),
    ('N', 'COR', 16, 'joint 的采样值比它的 VmHWM 与 maxrss 都高 2,318,336 字节'),
    ('N', 'COR', 21, '对已执行的检查成立到内核计数误差为止'),
    ('N', 'frozen/cl485_core.py', 126, 'raise ValueError("non-finite trajectory, probability or target")'),
    ('N', 'frozen/cl485_core.py', 140, 'raise ValueError("expected zero or twenty aligned finite donor directions")'),
    ('N', 'frozen/cl485_core.py', 154, 'tol = 128 * np.finfo(np.float64).eps * np.maximum(1., scale)'),
    ('N', 'frozen/cl485_core.py', 157, 'raise ArithmeticError("remainder bound failure")'),
    ('N', 'frozen/cl485_core.py', 159, 'raise ArithmeticError("gain-side 1 mm check failed")'),
    ('N', 'womdr/projection_sign.py', 193, "seed.add(w, arrays['traj'], arrays['probs'], ys[i], arrays['a_type']"),
    ('N', 'womdr/projection_sign.py', 240, "doc['failure'] = {'stage': stage, 'category': category_of(e)}"),
    # D
    ('D', 'womdr/seed_main.py', 111, "W.seed_state(seed, 'preflight')"),
    ('D', 'womdr/seed_main.py', 324, "W.seed_state(seed, 'complete', products_sha256=sha256_file(mp))"),
    ('D', 'womdr/seed_main.py', 333, "W.seed_state(seed, 'stopped')"),
    ('D', 'womdr/writers.py', 170, "p = os.path.join(self.root, 'run', 'STATUS.json')"),
    ('D', 'SPEC', 460, 'A stop ends its synthetic case.'),
    ('D', 'SPEC', 7, 'A:553–574 governs the real entry, including its unsuccessful paths.'),
    ('D', 'SPEC', 12, '**Preflight and failure.**'), ('D', 'SPEC', 13, '**Release.**'),
    ('D', 'SPEC', 41, 'the stand-in result including both wrappers and independent step 1a'),
    ('D', 'SPEC', 455, 'Each accepted wrapper stage BANDS.json, RUN_CHECKS.json, WRAPPER_VALUES.json'),
    ('D', 'SPEC', 486, 'Port and bind CL168/176'),
    ('D', 'SPEC', 588, 'cl306_womd_wrapper_port_and_window_order/SPEC_CL306_v0_2.md'),
    ('D', 'womdr/entry.py', 11, '4 registered stop (caught Stop); 3 CL168/CL176 run-check'),
    ('D', 'womdr/entry.py', 12, 'failure; 5 CL168 threshold-triplet mismatch; 7 wrapper precondition'),
    ('D', 'ADD', 551, '## 8. 先后顺序'), ('D', 'ADD', 559, '6. 真值运行只做一次；中途失败即停，不改代码重跑。'),
    ('D', 'ADD', 565, '9. **先后次序**'), ('D', 'ADD', 574, '5. 最终放行读取器（读取器放行）'),
    ('D', 'ADD', 576, '## 9. 冻结前要完成的事'),
    ('D', 'standin/harness.py', 380, "r = entry(cpath, d, ['seed', '20261007'])"),
    ('D', 'standin/harness.py', 386, "r = entry(cpath, d, ['seed', '20261006'], env=env)"),
    ('D', 'standin/harness.py', 393, "chk['joint_without_three_statuses_rc7'] = r['rc'] == 7"),
    ('D', 'standin/harness.py', 446, "os.path.join(root, 'refusal_entry'), ['seed', '20261006']"),
    ('D', 'standin/harness.py', 453, "get('category') == 'release_refused'"),
    ('D', 'standin/harness.py', 372, "before = open(os.path.join(base_run, 'run', 'STATUS.json'), 'rb').read()"),
    ('D', 'standin/harness.py', 60, "res = {'seeds': {s: entry(cpath, run, ['seed', str(s)], extra=rel_args) for s in SEEDS}"),
    ('D', 'standin/harness.py', 76, "p = os.path.join(run, 'seed', str(s), 'INPUT_STATUS.json')"),
    ('D', 'standin/harness.py', 496, "('gate_fail', dict(options={'gate_fail': (20261006, 'V')}, joint=False)),"),
    ('D', 'standin/harness.py', 641, "for k, s in (('receipt_mismatch', 20261007), ('control_fail', 20261008),"),
    ('D', 'T33', 494, "if 'STATUS.json' in files and os.path.basename(d) == 'run':"),
    ('D', 'T33', 540, 'roots, expected = run_roots(root), run_roots(baseline)'),
    ('D', 'T33', 542, 'if roots.get(k) != expected.get(k):'),
    ('D', 'womdr/seed_main.py', 138, "stage = 'receipts'"),
    ('D', 'womdr/seed_main.py', 105, "if mode == 'real' and not (release[0] and release[1]):"),
    ('D', 'womdr/seed_main.py', 162, 'REL.match_manifest(verified, cfg, pkg_root)'),
    ('D', 'womdr/seed_main.py', 164, "check_source_metadata(verified, mapping['prenative'], mapping['stage0'])"),
    ('D', 'womdr/writers.py', 113, "raise Stop('capacity', 'free disk would fall below the reserve')"),
    ('D', 'womdr/writers.py', 134, "raise Stop('writer_exists', 'target already written')"),
    ('D', 'womdr/writers.py', 233, "writer.json('run/STOP.json', rec, 'KL')"),
    ('D', 'standin/real_preaccess.py', 134, "rec['result'] = 'stopped'"),
    ('D', 'S27', 21, r"SPAWN = re.compile(r'\bsubprocess\b|\bos\.fork\b|\bmultiprocessing\b|\bPopen\b|\bos\.exec|\bos\.system\b|\bposix_spawn\b')"),
    # X: the draft statements
    ('X', 'ITEMS', 14, 'A 要先有三件还不存在的脚本：演练放行构造器、合成真值生成器、事后核对脚本'),
    ('X', 'ITEMS', 38, '读取之后会因数值停下的有五处'),
    ('X', 'ITEMS', 43, '写出之前只留 `draws` 与 `defined_state_equal`'),
    ('X', 'ITEMS', 46, '只在逐窗的行里（`cl131/scoring.py:130`），留在 241'),
    ('X', 'ITEMS', 48, '另有两处要求真值是 30 帧、全为有限值，不是容差'),
    ('X', 'ITEMS', 52, '噪声尺度只影响 J0 的量级和正增益有多少'),
    ('X', 'ITEMS', 61, '`step1a` 与 `statistics_core` 两处没有落盘的残差，只能报“未停下”'),
    ('X', 'ITEMS', 71, 'arms 各检查点读到的同一进程 VmRSS 都不可能超过它'),
    ('X', 'ITEMS', 128, '搜索路径由一个与子进程同命令行旗标、同目录、同环境的探测进程给出'),
    ('X', 'ITEMS', 129, '按真实顺序把全部导入走一遍'),
    ('X', 'ITEMS', 144, '其中有三个在访问之前已经导入过'),
    ('X', 'ITEMS', 145, 'stage-0 模块导入时又放进 UniTraj 根（`window_candidates_stage0_v2.py:22`）'),
    ('X', 'ITEMS', 146, '只核那一刻已载入的包外模块；访问之后才导入的不在其中'),
    ('X', 'ITEMS', 147, 'joint 进程不经过任何改搜索路径的代码，也不核放行与清单（R2）'),
    ('X', 'ITEMS', 147, '载入哪一份完全由启动时的 `PYTHONPATH` 决定'),
    ('X', 'ITEMS', 149, '这一段我核过，没有要反驳的'),
    ('X', 'ITEMS', 153, '其它非代码文件的打开次数须为 0'),
    ('X', 'ITEMS', 162, '执行 `item12.py:46-48` 与 `arms.py:62-70` 的导入语句'),
    ('X', 'ITEMS', 163, '的顺序导入，并执行 `readings.py:83` 的那条导入'),
    ('X', 'ITEMS', 165, '包外模块必须等于最终代码清单的 `files`，比较方法与 `release.py:326-332` 相同'),
    ('X', 'ITEMS', 173, '要在读取器里根除，就是 R5d 改代码一栏的做法'),
    ('X', 'ITEMS', 179, '它的全部键在 `release.py:250-253`'),
    ('X', 'ITEMS', 181, '这是登记补充第 190 行与修订 01 r3 第 40 行规定的'),
    ('X', 'ITEMS', 187, '要求用正式启动的解释器、`PYTHONPATH` 与变量运行（第 7 行）'),
    ('X', 'ITEMS', 225, '“被拒之后在同一运行根再启动并完成”一例还要先裁定规格第 460 行'),
    ('X', 'ITEMS', 230, '访问之前被拒的三个用例（顺序、环境、joint）各用一个新运行根'),
    ('X', 'ITEMS', 240, '第二次：完成，恰有一条 ACCESS'),
    ('X', 'ITEMS', 246, '同左，另断言没有 `STATUS.json`'),
    ('X', 'ITEMS', 248, '第 7 项要新加的比较由 N7 落实'),
    ('X', 'ITEMS', 324, '指 CL168、CL176 两个包装器（规格第 61、243 行），不是入口的返回码'),
    ('X', 'ITEMS', 332, '同在放行一节'),
    ('X', 'ITEMS', 341, '两种读法下代码都要 D(b)'),
    ('X', 'ITEMS', 359, '只去掉代码里的阻挡，续跑还要修订与另一份启动器'),
    ('X', 'GAPS', 23, '请用户在两条路里定：三件齐全；或只对容量一类让进程等而不退'),
    ('X', 'GAPS', 32, '且把四个目录放到搜索路径最前'),
    ('X', 'GAPS', 39, '部分：全部提前到清单核对之前导入'),
    ('X', 'GAPS', 56, 'S1 在访问之后另有四个与标签无关的失败条件'),
    ('X', 'GAPS', 57, '读取之后有五处数值核对会停下（四处容差 1e-9、一处 1e-6）'),
    ('X', 'PROC', 3, '进程树加上 C 的两种启动前子进程'),
    ('X', 'PROC', 63, '第 1–10、13–20 步会在真实评估侧无标签输入、正式环境、同一进程布局下各走一次'),
]
used = set()
for tag, key, k, part in A:
    p = FILES.get(key) or D / key
    if key not in FILES:
        used.add(key)
    body = lines(p)
    ok(k <= len(body) and part in body[k - 1], '%s %s:%d %r' % (tag, p.name, k, part[:60]))

want = {x[66:]: x[:64] for x in lines(S / 'stage/dev33.tar.sha256') if len(x) > 66}
for rel in sorted(used):
    ok(want.get(rel) == sha(D / rel), 'G dev33 member unchanged %s' % rel)


def tree(p):
    return ast.parse(p.read_bytes().decode('utf-8'))


def nodes(p):
    """(lineno, enclosing function or '<module>', kind, level, module, names) for every import node."""
    out = []

    def visit(node, fn):
        for ch in ast.iter_child_nodes(node):
            f = ch.name if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) else fn
            if isinstance(ch, ast.Import):
                out.append((ch.lineno, fn, 'Import', 0, None, [a.name for a in ch.names]))
            elif isinstance(ch, ast.ImportFrom):
                out.append((ch.lineno, fn, 'ImportFrom', ch.level, ch.module, [a.name for a in ch.names]))
            visit(ch, f)
    visit(tree(p), '<module>')
    return out


# J: module-level sys.path.insert in cl172_analysis
top = [s for s in tree(D / 'frozen/cl172_analysis.py').body if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
       and ast.unparse(s.value.func) == 'sys.path.insert'] if hasattr(ast, 'unparse') else None
if top is None:
    top = [s for s in tree(D / 'frozen/cl172_analysis.py').body if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call)
           and isinstance(s.value.func, ast.Attribute) and s.value.func.attr == 'insert'
           and isinstance(s.value.func.value, ast.Attribute) and s.value.func.value.attr == 'path']
ok([s.lineno for s in top] == [25], 'J frozen/cl172_analysis.py runs sys.path.insert at module level, line %s' % [s.lineno for s in top])
CLOSURE = ['common', 'draws', 'environment', 'inputs', 'item11', 'joint_main', 'projection_bindings', 'projection_sign',
           'projection_sign_joint', 'readings', 'release', 'step1a', 'wrappers', 'writers']
imp172 = sorted('%s:%d' % (m, ln) for m in CLOSURE for ln, fn, kind, lev, mod, names in nodes(D / 'womdr' / (m + '.py'))
                if 'cl172_analysis' in names or mod == 'cl172_analysis')
ok(imp172 == ['joint_main:236'], 'J among the 14 womdr closure modules only joint_main.py:236 imports cl172_analysis %s' % imp172)
# J: joint static closure through dev33 modules, by module name
DIRS = [D / 'womdr', D / 'cl298', D / 'frozen', D / 'cl131', D / 'scorer']
seen, todo, names_all = set(), [D / 'womdr' / (m + '.py') for m in CLOSURE], set()
while todo:
    p = todo.pop()
    if p in seen:
        continue
    seen.add(p)
    for ln, fn, kind, lev, mod, names in nodes(p):
        cands = []
        if kind == 'ImportFrom' and lev >= 1:
            cands = [mod] if mod else names
            base = [p.parent]
        else:
            cands = ([mod] if mod else []) + (names if kind == 'Import' else [])
            base = DIRS
        for c in cands:
            top_name = c.split('.')[0]
            names_all.add(top_name)
            for b in base:
                if (b / (top_name + '.py')).is_file():
                    todo.append(b / (top_name + '.py'))
                    break
print('note joint static closure files (%d): %s' % (len(seen), ' '.join(sorted(q.relative_to(D).as_posix() for q in seen))))
ok('cl162' not in names_all, 'J the joint static closure imports no cl162')
ok(not any(x.name.startswith('cl162') for x in D.rglob('*')), 'J no file or directory named cl162 in dev33')

# W: who imports womdr.wrappers and womdr.item11
imp = {}
for p in sorted((D / 'womdr').glob('*.py')):
    for ln, fn, kind, lev, mod, names in nodes(p):
        for target in ('wrappers', 'item11', 'joint_main'):
            if (kind == 'ImportFrom' and lev >= 1 and (mod == target or (not mod and target in names))) or \
               (kind == 'ImportFrom' and mod in ('womdr.' + target,)) or (kind == 'Import' and 'womdr.' + target in names):
                imp.setdefault(target, []).append('%s:%d' % (p.stem, ln))
print('note importers %s' % imp)
ok(sorted(x.split(':')[0] for x in imp.get('wrappers', [])) == ['item11', 'joint_main', 'noise'],
   'W womdr.wrappers is imported only by item11, joint_main, noise')
ok([x.split(':')[0] for x in imp.get('item11', [])] == ['joint_main'], 'W item11 is imported only by joint_main')
ok(imp.get('joint_main') == ['entry:68'], 'W joint_main is imported only at entry.py:68')

# D: spec lines 61 and 243 do not contain 'wrapper'; addendum 559 and 574 lie in section 8
spec = lines(FILES['SPEC'])
ok('wrapper' not in spec[60].lower() and 'wrapper' not in spec[242].lower(), 'D spec lines 61 and 243 do not contain "wrapper"')
add = lines(FILES['ADD'])
heads = [i + 1 for i, x in enumerate(add) if x.startswith('## ')]
sec = lambda k: max(h for h in heads if h <= k)
ok(sec(559) == 551 and sec(574) == 551 and min(h for h in heads if h > 551) == 576,
   'D addendum 04 lines 559 and 574 both lie in section 8 (lines 551-575)')
# D: lines of standin naming STATUS.json (not INPUT_STATUS.json)
files = sorted((D / 'standin').glob('*.py'))
st = sorted('%s:%d' % (p.name, i + 1) for p in files for i, x in enumerate(lines(p)) if re.search(r'(?<!INPUT_)STATUS\.json', x))
print('note standin lines naming STATUS.json: %s' % st)
ok({'harness.py:369', 'harness.py:372', 'harness.py:376', 'harness_s02.py:472', 'harness_more.py:318'} <= set(st),
   'D STATUS.json is read at harness.py:369, 372, 376, harness_s02.py:472, harness_more.py:318')
print('## review re-derivation: compared %d, failed %d' % (n, failed))
sys.exit(1 if failed else 0)
