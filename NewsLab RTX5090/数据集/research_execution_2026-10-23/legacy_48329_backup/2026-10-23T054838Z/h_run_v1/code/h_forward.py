"""h_run_v1 forward runner. One backbone per process:  python h_forward.py SF|WF verify|formal

The harness (environment variables, GPU idle check, registration check, vendors(), determinism settings,
adapter loading with seed 20261006) follows h_precount_v2/swap_repro.py (archived copy: vendor_copies/).
Input assembly, forward and J are h_data.py = byte-identical copy of data.py + shift/delete additions:
  agents = [ego; pool[ranks]] by mapping(); forward by modes_batch() with a one-element batch (FP32);
  Top-1 ADE by gains_J(); WF minADE@6 by metrics().
verify : registration 7.1 a-h (+13.2). Only differences/equalities are stored; no D, no summary.
formal : registration 8. One CSV row per forward; progress and finiteness only.
"""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1', 'start with PYTHONDONTWRITEBYTECODE=1'
os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'; os.environ['OMP_NUM_THREADS'] = '2'; os.environ['MKL_NUM_THREADS'] = '2'
import io, json, csv, signal, subprocess, time, traceback
from pathlib import Path
import numpy as np
CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
from hcommon import *
sys.path.insert(0, str(OUT / 'analysis_code'))
import hrecords as hr

TOL_BASE = 2e-5; TOL_REPEAT = 1e-5; TOL_SHIFT_LEN = 2e-5; ADAPTER_SEED = 20261006
COUNT = {}; HOOK = {}


def gpu_state():
    used = int(subprocess.check_output(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits']).decode().split()[0])
    apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader']).decode().split()
    return used, apps


def code_version():
    files = {'code/h_forward.py': CODE / 'h_forward.py', 'code/h_data.py': CODE / 'h_data.py', 'code/hcommon.py': CODE / 'hcommon.py', 'analysis_code/hrecords.py': OUT / 'analysis_code/hrecords.py'}
    sh = {k: sha_file(p) for k, p in files.items()}
    return sh, sha_bytes('\n'.join('%s:%s' % (k, sh[k]) for k in sorted(sh)).encode())


def bits(x):
    return np.ascontiguousarray(x).view(np.uint32)


def check_shift(T0, T, row, valid, delta):
    """Shift tensor: only columns 0,1 of the valid frames of the selected agent row may differ from S0;
    displacement length equals delta within 2e-5 m; every other element is bit-identical."""
    check(T.shape == T0.shape and T.dtype == np.float32 and T0.dtype == np.float32, 'shift tensor shape/dtype')
    allowed = np.zeros(T0.shape, bool); allowed[row, valid, 0] = True; allowed[row, valid, 1] = True
    check(not ((bits(T) != bits(T0)) & ~allowed).any(), 'shift changed an element outside x,y of the valid frames of the selected agent')
    if not valid.any(): return 0.0
    d = np.hypot(T[row, valid, 0].astype(np.float64) - T0[row, valid, 0].astype(np.float64), T[row, valid, 1].astype(np.float64) - T0[row, valid, 1].astype(np.float64))
    err = float(np.max(np.abs(d - delta))); check(err <= TOL_SHIFT_LEN, 'shift length differs from delta by %g m' % err); return err


def check_delete(T0, T, row):
    """Deletion tensor: the remaining K-1 agent rows (and ego) are bit-identical to the S0 rows, same order."""
    keep = [r for r in range(T0.shape[0]) if r != row]
    check(T.shape == (T0.shape[0] - 1,) + T0.shape[1:] and T.dtype == np.float32 and T.tobytes() == T0[keep].tobytes(), 'deletion tensor differs from the S0 rows')


def main(name, mode):
    check(name in MODELS and mode in ('verify', 'formal'), 'usage: h_forward.py SF|WF verify|formal')
    files_sha, version = code_version(); t_start = utc()
    (OUT / 'ledger_attempts').mkdir(exist_ok=True)
    att_path = OUT / 'ledger_attempts' / ('%s_%s_%s_%d.json' % (time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()), name, mode, os.getpid()))
    att = dict(model=name, phase=mode, pid=os.getpid(), code_version=version, code_sha256=files_sha, start_utc=t_start, end_utc=None, result='running', reason='', forwards=0, forwards_by_type={})
    def save_att(): att.update(forwards=int(sum(COUNT.values())), forwards_by_type=dict(COUNT)); write_json(att_path, att)
    save_att()
    def on_signal(sig, frame): raise KeyboardInterrupt('signal %d' % sig)
    signal.signal(signal.SIGTERM, on_signal); signal.signal(signal.SIGINT, on_signal)
    try:
        res = run(name, mode, version, files_sha, save_att)
        att.update(result='passed' if res else 'failed', reason='' if res else 'verification criterion not met; see verify/verify_%s.json' % name)
    except BaseException as e:
        att.update(result='interrupted' if isinstance(e, KeyboardInterrupt) else 'failed', reason=repr(e)[:2000], traceback=traceback.format_exc()[-6000:])
        att['end_utc'] = utc(); save_att(); raise
    att['end_utc'] = utc(); save_att()
    return 0 if res else 1


def run(name, mode, version, files_sha, save_att):
    used, apps = gpu_state(); check(used < 200 and not apps, 'GPU not idle: %d MiB, compute apps %s' % (used, apps))
    ctx = Ctx(); plan = ctx.plan; k = ctx.K[name]; wf = (name == 'WF')
    # ---- frozen inputs of the earlier steps ----
    st = json.loads((OUT / 'structure' / ('structure_%s.json' % name)).read_text()); am = load_action_map(name); sh = load_shift_table(name); sf = load_shuffle_table(name)
    tabs = json.loads((OUT / 'tables/TABLES_SHA256.json').read_text())['files']
    for p in [OUT / 'tables' / ('shift_table_%s.npz' % name), OUT / 'tables' / ('shuffle_table_%s.npz' % name)]: check(sha_file(p) == tabs[str(p)]['sha256'], 'frozen table changed: ' + str(p))
    check(sha_file(OUT / 'structure' / ('action_map_%s.npz' % name)) == st['action_map']['sha256'], 'action map changed')
    fz = json.loads((OUT / 'analysis_code/FREEZE.json').read_text())                      # analysis code is frozen before any forward
    for fn, h in fz['files_sha256'].items(): check(sha_file(OUT / 'analysis_code' / fn) == h, 'frozen analysis code changed: ' + fn)
    manifest = {e['path']: e['sha256'] for e in json.loads((OUT / 'inputs_manifest.json').read_text())['entries']}
    sids = [str(s) for s in am['scene_ids']]; W = len(sids); check(sids == sorted(sids) and W == EXPECT[name]['windows'] and int(am['K']) == k, 'windows')
    check([str(s) for s in sh['scene_ids']] == sids and [str(s) for s in sf['scene_ids']] == sids, 'table windows')
    groups = [str(g) for g in am['groups']]; off = am['offsets']; lof = am['legal_out_offsets']; soff = sh['offsets']
    Mw = [int(x) for x in am['M_w']]; kw = [int(x) for x in am['k_w']]; nw = [int(x) for x in am['n_w']]
    planned_formal = sum(1 + 5 * Mw[w] + kw[w] for w in range(W)); check(planned_formal == EXPECT[name]['formal'], 'planned formal forward count')
    # ---- existing helpers, imported unchanged; model ----
    sys.path.insert(0, str(SRC)); import common
    check(Path(common.__file__).resolve() == SRC / 'common.py', 'wrong common.py')
    import h_data as data
    check(Path(data.__file__).resolve() == CODE / 'h_data.py', 'wrong h_data.py')
    common.verify_registration(); common.vendors()
    tm = ctx.js(SRC / 'teacher_manifest.json'); spec = tm['specs'][name]
    import torch
    check(torch.cuda.is_available(), 'no CUDA'); torch.set_num_threads(2); torch.use_deterministic_algorithms(True); torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
    from cross_backbone.adapters import SkillFormerAdapter, WayformerAdapter
    import cross_backbone.adapters as adm
    check(Path(adm.__file__).resolve() == BASE / 'selector_selection_conditioned_v1/dev_vendor/cross_backbone/adapters.py' and sha_file(adm.__file__) == sha_file(OUT / 'vendor_copies/adapters.py'), 'adapters.py differs from the archived copy')
    ad = (SkillFormerAdapter if name == 'SF' else WayformerAdapter)(spec, 'cuda:0', ADAPTER_SEED); torch.set_num_threads(2); check(ad.get_K() == k, 'K')
    pl = ad.model if wf else ad.native.pl
    check(not pl.training and all(not p.requires_grad for p in pl.parameters()), 'model is not frozen / eval')
    check(all(p.dtype == torch.float32 for p in pl.parameters()), 'model is not FP32')
    rt = dict(torch=torch.__version__, GPU=torch.cuda.get_device_name(0), deterministic=torch.are_deterministic_algorithms_enabled(), matmul_tf32=torch.backends.cuda.matmul.allow_tf32,
              cudnn_tf32=torch.backends.cudnn.allow_tf32, cudnn_benchmark=torch.backends.cudnn.benchmark, CUBLAS_WORKSPACE_CONFIG=os.environ['CUBLAS_WORKSPACE_CONFIG'], threads=torch.get_num_threads(),
              dont_write_bytecode=sys.dont_write_bytecode, gpu_used_MiB_before=used, compute_apps_before=apps, adapter_seed=ADAPTER_SEED, batch_size=1, precision='FP32', eval_mode=True)
    check(rt['torch'] == '2.7.1+cu118' and rt['GPU'] == 'NVIDIA GeForce RTX 4090' and rt['deterministic'] and not rt['matmul_tf32'] and not rt['cudnn_tf32'], 'runtime differs from the label-generation record: ' + str(rt))
    rt['modules_from_existing_dirs'] = sorted({m.__file__ for m in list(sys.modules.values()) if getattr(m, '__file__', None) and m.__file__.startswith(str(BASE) + '/') and not m.__file__.startswith(str(OUT) + '/') and '/envs/' not in m.__file__})
    if wf and mode == 'verify':                                                           # read-only observer of the decoder output (mode scores, all modes)
        ad.model.model.decoder.register_forward_hook(lambda m, i, o: HOOK.update(scores=o[0].detach().float().cpu().numpy(), trajs=o[1].detach().float().cpu().numpy()))

    def fwd(a, ranks, sid, kind):
        y = data.modes_batch(ad, name, a, [tuple(ranks)], sid); COUNT[kind] = COUNT.get(kind, 0) + 1
        check(y.dtype == np.float32 and y.shape == (1, 6 if wf else 1, 30, 2), 'output shape/dtype'); return y

    def Jof(y, a):
        jt = float(data.gains_J(ad, name, y, a['labels'])[0]); jm = float(data.metrics(y[0], a['labels'])['minADE']) if wf else None
        check(np.isfinite(jt) and (jm is None or np.isfinite(jm)), 'non-finite J'); return jt, jm

    def window(w):
        sid = sids[w]; p = SRC / 'data' / name / sid / 'native.npz'; a = ctx.npz(p, sid)
        check(ctx.read[str(p)][0] == manifest[str(p)], 'native.npz changed ' + sid); check(ctx.qgroup[sid] == groups[w], 'group ' + sid)
        check(a['pool'].dtype == np.float32 and a['ego'].dtype == np.float32 and len(a['pool']) == int(am['N'][w]), 'native arrays ' + sid)
        base = tuple(range(k)); T0 = data.mapping(a, base, sid)['agents']
        check(T0.tobytes() == a['baseline_agents'].tobytes() and T0.shape == (k + 1, 20, 9), 'S0 tensor is not the native baseline ' + sid)
        legal = [int(x) for x in am['legal_out_rank0'][lof[w]:lof[w + 1]]]; obj = [int(x) for x in sh['obj_index'][soff[w]:soff[w + 1]]]; th = [float(x) for x in sh['theta'][soff[w]:soff[w + 1]]]
        check(len(obj) == Mw[w] and len(legal) == kw[w], 'table rows ' + sid)
        valid = {r: valid_frames(a['pool'][r]) for r in legal}
        for r in legal: check(np.array_equal(valid[r], data.h_valid_frames(a['pool'][r])), 'valid-frame rule mismatch')
        return sid, a, base, T0, legal, obj, th, valid

    def shifted(a, base, T0, sid, rank, valid, delta, theta):
        a2 = data.h_shift(a, rank, delta, theta); T = data.mapping(a2, base, sid)['agents']; err = check_shift(T0, T, 1 + rank, valid, delta); return a2, T, err

    if mode == 'verify':
        return verify(name, version, files_sha, rt, ctx, data, am, st, sf, sids, groups, W, k, wf, Mw, kw, nw, off, window, shifted, fwd, Jof, save_att, planned_formal)
    return formal(name, version, files_sha, rt, ctx, data, sids, groups, W, k, wf, Mw, kw, window, shifted, fwd, Jof, save_att, planned_formal)


def verify(name, version, files_sha, rt, ctx, data, am, st, sf, sids, groups, W, k, wf, Mw, kw, nw, off, window, shifted, fwd, Jof, save_att, planned_formal):
    vdir = OUT / 'verify'; vdir.mkdir(exist_ok=True); tag = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()); R = dict(model=name, code_version=version, code_sha256=files_sha, started_utc=utc(), runtime=rt)
    # ---------------- e. input integrity (CPU, no forward) over every tensor of the formal run ----------------
    e = dict(shift_tensors=0, delete_tensors=0, max_shift_length_error_m=0.0, swap_tensors_rebuilt=0, null_tensors=0, null_tensors_value_equal=0, null_tensors_bit_equal=0)
    for w in range(W):
        sid, a, base, T0, legal, obj, th, valid = window(w)
        for delta in DELTAS:
            for s in range(Mw[w]):
                rank = legal[obj[s]]; _, _, err = shifted(a, base, T0, sid, rank, valid[rank], delta, th[s]); e['shift_tensors'] += 1; e['max_shift_length_error_m'] = max(e['max_shift_length_error_m'], err)
        for o in legal:
            check_delete(T0, data.mapping(a, data.h_delete(base, o), sid)['agents'], 1 + o); e['delete_tensors'] += 1
        if w < 10:
            n = int(am['N'][w]); oo = am['out_rank0'][off[w]:off[w + 1]]; ii = am['cand0'][off[w]:off[w + 1]]
            for index in range(nw[w]):
                o = int(oo[index]); i = int(ii[index]); r = tuple(sorted(set(range(k)) - {o} | {k + i})); check(len(set(r)) == len(r) == k, 'same-K')       # data.py:103
                Ts = data.mapping(a, r, sid)['agents']; Td = data.mapping(a, data.h_delete(base, o), sid)['agents']
                check(Ts.shape == T0.shape and Ts[-1].tobytes() == a['pool'][k + i].tobytes() and Ts[:-1].tobytes() == Td.tobytes(), 'S_{o->i}: in agent not in the last row or other rows differ from S0 minus o ' + sid)
                e['swap_tensors_rebuilt'] += 1
            for s in range(5):
                rank = legal[obj[s]]; _, T, _ = shifted(a, base, T0, sid, rank, valid[rank], 0.0, th[s]); e['null_tensors'] += 1
                e['null_tensors_value_equal'] += int(np.array_equal(T, T0)); e['null_tensors_bit_equal'] += int(T.tobytes() == T0.tobytes())
    e['passed'] = (e['shift_tensors'] == 5 * sum(Mw) and e['delete_tensors'] == sum(kw) and e['swap_tensors_rebuilt'] == sum(nw[:10]) and e['null_tensors'] == 50 == e['null_tensors_value_equal'])
    e['criterion'] = 'shift: only x,y of the valid frames of the selected agent differ, |length - delta| <= 2e-5 m, all else bit-identical; delete: K-1 rows bit-identical and in order; S_{o->i} (first 10 windows, all swaps): in agent in the last row, other K-1 rows bit-identical to S0 minus o'
    R['e_input_integrity'] = e; save_att()
    # ---------------- forwards ----------------
    A = []; D = []; B = []; C = []; H = []; keep = {}
    with open(vdir / ('a_baseline_%s_%s.csv' % (name, tag)), 'w', newline='') as fa, open(vdir / ('d_shuffle_%s_%s.csv' % (name, tag)), 'w', newline='') as fd:
        wa = csv.writer(fa); wd = csv.writer(fd)
        wa.writerow(['scene_id', 'abs_diff_top1_ADE_m', 'abs_diff_minADE6_m']); wd.writerow(['scene_id', 'identity_permutation', 'abs_diff_J_top1_m', 'abs_diff_minADE6_m', 'traj_max_abs_diff_returned_modes_m', 'traj_max_abs_diff_by_query_index_m', 'top1_mode_changed', 'top6_set_changed'])
        for w in range(W):
            sid, a, base, T0, legal, obj, th, valid = window(w)
            info = ctx.js(SRC / 'data' / name / sid / 'complete.json', sid); j0 = float(info['J0']); m0 = float(info['baseline_metrics']['minADE'])     # stored baseline (batch size 1)
            # a. baseline reproduction
            y0 = fwd(a, base, sid, 'a_baseline'); jt0, jm0 = Jof(y0, a); h0 = {kk: v.copy() for kk, v in HOOK.items()}
            da = abs(jt0 - j0); dm = abs(jm0 - m0) if wf else None; A.append((da, dm)); wa.writerow([sid, repr(da), '' if dm is None else repr(dm)])
            # d. slot shuffle (frozen table): contents move with their slot, ego stays in row 0
            perm = [int(x) for x in sf['perm'][w]]; check(sorted(perm) == list(range(k)), 'permutation'); Tp = data.mapping(a, perm, sid)['agents']
            check(Tp[0].tobytes() == T0[0].tobytes() and Tp[1:].tobytes() == T0[1:][perm].tobytes(), 'shuffle tensor ' + sid)
            yp = fwd(a, perm, sid, 'd_shuffle'); jtp, jmp = Jof(yp, a); hp = {kk: v.copy() for kk, v in HOOK.items()}
            row = dict(identity=int(perm == list(range(k))), d_top=abs(jtp - jt0), d_min=abs(jmp - jm0) if wf else None, traj=float(np.max(np.abs(yp - y0))), trajq=None, top1=None, top6=None)
            if wf:
                row['trajq'] = float(np.max(np.abs(hp['trajs'][..., :2] - h0['trajs'][..., :2]))); row['top1'] = int(int(np.argmax(hp['scores'][0])) != int(np.argmax(h0['scores'][0])))
                row['top6'] = int(set(np.argsort(-hp['scores'][0], kind='stable')[:6].tolist()) != set(np.argsort(-h0['scores'][0], kind='stable')[:6].tolist()))
            D.append(row); wd.writerow([sid, row['identity'], repr(row['d_top']), '' if row['d_min'] is None else repr(row['d_min']), repr(row['traj']), '' if row['trajq'] is None else repr(row['trajq']), '' if row['top1'] is None else row['top1'], '' if row['top6'] is None else row['top6']])
            if w < 10:
                for s in range(5):
                    rank = legal[obj[s]]
                    # b. repeated forward, delta = 20 cm
                    a2, _, _ = shifted(a, base, T0, sid, rank, valid[rank], 0.20, th[s]); y1 = fwd(a2, base, sid, 'b_repeat'); y2 = fwd(a2, base, sid, 'b_repeat'); j1 = Jof(y1, a); j2 = Jof(y2, a)
                    B.append((abs(j1[0] - j2[0]), abs(j1[1] - j2[1]) if wf else None, float(np.max(np.abs(y1 - y2)))))
                    # c. null perturbation, delta = 0: output bit-identical to the baseline output
                    a3, T3, _ = shifted(a, base, T0, sid, rank, valid[rank], 0.0, th[s]); y3 = fwd(a3, base, sid, 'c_null'); h3 = {kk: v.copy() for kk, v in HOOK.items()}
                    C.append((y3.tobytes() == y0.tobytes(), all(h3[kk].tobytes() == h0[kk].tobytes() for kk in h0), np.array_equal(T3, T0)))
                # h. deletion input forward: object of draw 1; shape and finiteness only, no J
                rank = legal[obj[0]]; yh = fwd(a, data.h_delete(base, rank), sid, 'h_delete'); hh = {kk: v.copy() for kk, v in HOOK.items()}
                H.append(dict(scene_id=sid, deleted_rank=rank + 1, traj_shape=list(yh.shape), traj_shape_equals_baseline=(yh.shape == y0.shape), traj_finite=bool(np.isfinite(yh).all()),
                              mode_scores_shape=(list(hh['scores'].shape) if wf else None), mode_scores_shape_equals_baseline=((hh['scores'].shape == h0['scores'].shape) if wf else None), mode_scores_finite=(bool(np.isfinite(hh['scores']).all()) if wf else None)))
            if w % 50 == 0: save_att()
    mx = lambda v: float(max(v)) if v else None
    R['a_baseline'] = dict(windows=len(A), stored_fields='complete.json: J0' + (', baseline_metrics.minADE' if wf else ''), tolerance_m=TOL_BASE, max_abs_diff_top1_ADE_m=mx([x[0] for x in A]),
                           max_abs_diff_minADE6_m=(mx([x[1] for x in A]) if wf else None), windows_exactly_equal_top1=int(sum(x[0] == 0 for x in A)), per_window_file='verify/a_baseline_%s_%s.csv' % (name, tag))
    R['a_baseline']['passed'] = len(A) == W and R['a_baseline']['max_abs_diff_top1_ADE_m'] <= TOL_BASE and (not wf or R['a_baseline']['max_abs_diff_minADE6_m'] <= TOL_BASE)
    R['b_repeat'] = dict(inputs=len(B), forwards=2 * len(B), delta_m=0.20, tolerance_m=TOL_REPEAT, max_abs_diff_J_top1_m=mx([x[0] for x in B]), max_abs_diff_minADE6_m=(mx([x[1] for x in B]) if wf else None), max_traj_abs_diff_m=mx([x[2] for x in B]))
    R['b_repeat']['passed'] = len(B) == 50 and R['b_repeat']['max_abs_diff_J_top1_m'] <= TOL_REPEAT and (not wf or R['b_repeat']['max_abs_diff_minADE6_m'] <= TOL_REPEAT)
    R['c_null'] = dict(inputs=len(C), output_bit_identical=int(sum(x[0] for x in C)), decoder_output_bit_identical=(int(sum(x[1] for x in C)) if wf else None), input_tensor_equal_to_S0=int(sum(x[2] for x in C)), criterion='trajectory output bit-identical to the baseline output of the window')
    R['c_null']['passed'] = len(C) == 50 and R['c_null']['output_bit_identical'] == 50
    crit = [r['d_min'] if wf else r['d_top'] for r in D]
    R['d_shuffle'] = dict(windows=len(D), criterion='minADE@6' if wf else 'J (Top-1 ADE)', tolerance_m=TOL_BASE, max_abs_diff_criterion_m=mx(crit), windows_over_tolerance=int(sum(c > TOL_BASE for c in crit)), identity_permutations=int(sum(r['identity'] for r in D)),
                          recorded_only=dict(max_traj_abs_diff_returned_modes_m=mx([r['traj'] for r in D]), max_traj_abs_diff_by_query_index_m=(mx([r['trajq'] for r in D]) if wf else None),
                                             windows_top1_mode_changed=(int(sum(r['top1'] for r in D)) if wf else None), windows_top6_set_changed=(int(sum(r['top6'] for r in D)) if wf else None),
                                             max_abs_diff_top1_ADE_m=mx([r['d_top'] for r in D]), max_abs_diff_top1_ADE_m_among_top1_unchanged=(mx([r['d_top'] for r in D if not r['top1']]) if wf else None)),
                          per_window_file='verify/d_shuffle_%s_%s.csv' % (name, tag))
    R['d_shuffle']['passed'] = len(D) == W and R['d_shuffle']['windows_over_tolerance'] == 0
    R['f_structure'] = dict(source='structure/structure_%s.json' % name, windows=st['windows'], recordings=st['recordings'], complete_pairing_all_windows=st['complete_pairing_all_windows'], M_sum=st['M_sum'],
                            S0_agents_with_invalid_frames=st['history_validity']['S0_agents_with_invalid_frames'], action_map_sha256=st['action_map']['sha256'],
                            passed=bool(st['complete_pairing_all_windows'] and st['n_w_ge_k_w_all_windows'] and st['duplicate_actions'] == 0 and st['windows'] == EXPECT[name]['windows'] and st['M_sum'] == EXPECT[name]['M_sum']))
    exp = dict(a_baseline=W, d_shuffle=W, b_repeat=100, c_null=50, h_delete=10); tot = int(sum(COUNT.values()))
    R['g_counts'] = dict(verification_forwards=dict(COUNT), verification_total=tot, verification_registered=EXPECT[name]['verify'], formal_planned=planned_formal, formal_registered=EXPECT[name]['formal'],
                         formal_per_window='1 + 5*M_w + k_w', passed=(dict(COUNT) == exp and tot == EXPECT[name]['verify'] and planned_formal == EXPECT[name]['formal']))
    R['h_delete_forward'] = dict(windows=len(H), rows=H, mode_scores='decoder classifier output (logit per mode query, used by predict() only for top-k ordering)' if wf else None,
                                 passed=(len(H) == 10 and all(r['traj_shape_equals_baseline'] and r['traj_finite'] for r in H) and (not wf or all(r['mode_scores_shape_equals_baseline'] and r['mode_scores_finite'] for r in H))))
    used, apps = gpu_state(); R['gpu_after'] = dict(used_MiB=used, compute_apps=apps)
    R['passed'] = all(R[kk]['passed'] for kk in ['a_baseline', 'b_repeat', 'c_null', 'd_shuffle', 'e_input_integrity', 'f_structure', 'g_counts', 'h_delete_forward'])
    R['finished_utc'] = utc(); R['files_read'] = len(ctx.read)
    write_json(vdir / ('verify_%s_%s.json' % (name, tag)), R)
    if R['passed']: write_json(vdir / ('verify_%s.json' % name), R)          # the latest fully passing verification of this model
    show = {kk: (v if kk != 'h_delete_forward' else {x: y for x, y in v.items() if x != 'rows'}) for kk, v in R.items() if kk not in ('runtime', 'code_sha256')}
    print(json.dumps(show, ensure_ascii=False, indent=1)); print('VERIFY', name, 'PASSED' if R['passed'] else 'FAILED', flush=True)
    return R['passed']


def formal(name, version, files_sha, rt, ctx, data, sids, groups, W, k, wf, Mw, kw, window, shifted, fwd, Jof, save_att, planned_formal):
    fdir = OUT / 'formal'; fdir.mkdir(exist_ok=True); final = fdir / ('records_%s.csv' % name); part = fdir / ('records_%s.csv.partial_%d' % (name, os.getpid())); done = fdir / ('COMPLETE_%s.json' % name)
    check(not final.exists() and not done.exists(), 'formal output already exists: H is run formally once')
    vs = json.loads((OUT / 'VERIFY_SUMMARY.json').read_text()); v = json.loads((OUT / 'verify' / ('verify_%s.json' % name)).read_text())
    check(vs['passed'] is True and vs['code_version'] == version and v['passed'] is True and v['code_version'] == version, 'formal run requires the last fully passing verification of this exact code version')
    started = utc(); t0 = time.time(); nrow = 0; max_err = 0.0
    with open(part, 'w', newline='', encoding='utf-8') as fh:
        wr = csv.writer(fh); wr.writerow(hr.REC_FIELDS)
        for w in range(W):
            sid, a, base, T0, legal, obj, th, valid = window(w); g = groups[w]; before = int(sum(COUNT.values())); rows = []
            y0 = fwd(a, base, sid, 'base'); jt, jm = Jof(y0, a); rows.append(hr.base_row(name, sid, g, jt, jm))
            for delta in DELTAS:
                for s in range(Mw[w]):
                    rank = legal[obj[s]]; a2, _, err = shifted(a, base, T0, sid, rank, valid[rank], delta, th[s]); max_err = max(max_err, err)
                    jt, jm = Jof(fwd(a2, base, sid, 'shift'), a); rows.append(hr.shift_row(name, sid, g, s + 1, rank + 1, th[s], delta, jt, jm))
            for pos, o in enumerate(legal):
                r = data.h_delete(base, o); check_delete(T0, data.mapping(a, r, sid)['agents'], 1 + o)
                jt, jm = Jof(fwd(a, r, sid, 'delete'), a); rows.append(hr.delete_row(name, sid, g, pos + 1, o + 1, jt, jm))
            check(int(sum(COUNT.values())) - before == 1 + 5 * Mw[w] + kw[w] == len(rows), 'per-window forward count ' + sid)
            wr.writerows(rows); fh.flush(); nrow += len(rows)
            write_json(fdir / ('progress_%s.json' % name), dict(model=name, pid=os.getpid(), windows_done=w + 1, windows=W, forwards=int(sum(COUNT.values())), planned=planned_formal, all_finite=True, last_scene=sid, utc=utc(), elapsed_s=round(time.time() - t0, 1)))
            if w % 10 == 0: save_att()
    exp = dict(base=W, shift=5 * sum(Mw), delete=sum(kw)); tot = int(sum(COUNT.values()))
    check(dict(COUNT) == exp and tot == planned_formal == EXPECT[name]['formal'] == nrow, 'formal forward count: %s' % dict(COUNT))
    with open(part, newline='', encoding='utf-8') as fh:
        rd = csv.reader(fh); check(next(rd) == hr.REC_FIELDS and sum(1 for _ in rd) == nrow, 'records file does not read back')
    part.replace(final); used, apps = gpu_state()
    write_json(done, dict(model=name, complete=True, records=str(final), sha256=sha_file(final), rows=nrow, forwards=dict(COUNT), forwards_total=tot, registered=EXPECT[name]['formal'], windows=W,
                          started_utc=started, finished_utc=utc(), elapsed_s=round(time.time() - t0, 1), pid=os.getpid(), code_version=version, code_sha256=files_sha, runtime=rt,
                          per_tensor_assertions=dict(shift=exp['shift'], delete=exp['delete'], max_shift_length_error_m=max_err), all_finite=True, gpu_after=dict(used_MiB=used, compute_apps=apps), files_read=len(ctx.read)))
    print('FORMAL', name, 'COMPLETE', tot, 'forwards', round(time.time() - t0, 1), 's', flush=True)
    return True


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
