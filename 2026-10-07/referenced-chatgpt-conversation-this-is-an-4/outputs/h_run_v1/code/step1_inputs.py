"""h_run_v1 step 1: locate inputs, record path/size/SHA256, verify the stored-baseline fields and the
Part A (lc_supplement_v1) inputs. Read-only, CPU, no forward. gains.npz files are only hashed here and
their npy headers read; no gain value is parsed. Outcome fields of complete.json (J0, baseline_metrics)
are only type-checked; none is printed."""
import os, sys, io, json, csv, math
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hcommon import *

ROLE = {}


def add(ctx, p, role, sid=None):
    b = ctx.rd(p, sid); ROLE[str(p)] = role; return b


def find_lines(text, needles):
    """Line numbers (1-based) at which each needle occurs exactly once."""
    lines = text.splitlines(); out = {}
    for key, needle in needles.items():
        hit = [i + 1 for i, l in enumerate(lines) if needle in l]
        check(len(hit) == 1, 'expected exactly one line with %r, found %s' % (needle, hit)); out[key] = hit[0]
    return out


BASELINE_NEEDLES = dict(
    baseline_forward="baseline=tuple(range(min(k,n)));y0=modes_batch(ad,name,a,[baseline],sid)",
    J0_value="j0=float(gains_J(ad,name,y0,a['labels'])[0])",
    J0_stored="J0=j0,baseline_metrics=metrics(y0[0],a['labels'])",
    swap_batches="for offset in range(0,count,plan['gain_batch']):",
    swap_index_loop="for index in range(offset,min(offset+plan['gain_batch'],count)):",
    swap_divmod="o,i=divmod(index,n-k);r=tuple(sorted(set(range(k))-{o}|{k+i}));assert len(set(r))==len(r)==k;rr.append(r)",
    swap_store_J1="yy=modes_batch(ad,name,a,rr,sid);j1[offset:offset+len(rr)]=gains_J(ad,name,yy,a['labels'])",
    gains_saved="d=j0-j1;save_npz(folder/'gains.npz',D=d,J1=j1,**supp);oldpol=[]",
    tokens_stored="tokens=tokens,old_policies=oldpol",
)


def main():
    out_manifest = new_output(OUT / 'inputs_manifest.json'); out_sum = new_output(OUT / 'step1_summary.json')
    ctx = Ctx(); S = dict(started_utc=utc())
    ROLE[str(SRC / 'plan.json')] = 'plan'; ROLE[str(PART)] = 'sealed-group ID list (used only to exclude)'

    # ---------- reusable scripts: copy first, record both hashes, build on the copies ----------
    vc = OUT / 'vendor_copies'; check(not vc.exists(), 'vendor_copies exists'); vc.mkdir()
    pairs = [(SRC / 'data.py', 'data.py'), (SRC / 'source_history/data.py', 'data_registered_original.py'),
             (PC2 / 'swap_repro.py', 'swap_repro.py'),
             (BASE / 'selector_selection_conditioned_v1/dev_vendor/cross_backbone/adapters.py', 'adapters.py')]
    copies = []
    for src, dst in pairs:
        b = add(ctx, src, 'reused script (original)'); (vc / dst).write_bytes(b)
        copies.append(dict(original=str(src), original_sha256=sha_bytes(b), copy=str(vc / dst), copy_sha256=sha_file(vc / dst)))
        check(copies[-1]['original_sha256'] == copies[-1]['copy_sha256'], 'copy differs ' + dst)
    add_b = (OUT / 'code/h_data_additions.py').read_bytes(); base_b = (vc / 'data.py').read_bytes()
    hd = new_output(OUT / 'code/h_data.py'); hd.write_bytes(base_b + add_b)
    check(hd.read_bytes()[:len(base_b)] == base_b, 'h_data.py prefix is not the data.py copy')
    write_json(vc / 'COPY_SHA256.json', dict(copies=copies, h_data=dict(path=str(hd), sha256=sha_file(hd), built_as='vendor_copies/data.py + code/h_data_additions.py',
               prefix_bytes_identical_to_copy=len(base_b), additions_sha256=sha_bytes(add_b)),
               note='adapters.py is archived unchanged; the run imports the original (package-relative imports), asserting the same SHA256'))
    S['copies'] = copies; S['h_data_sha256'] = sha_file(hd)

    # ---------- label-generation code and records ----------
    reg = json.loads(add(ctx, SRC / 'REGISTRATION.json', 'label-generation registration'))
    rep = json.loads(add(ctx, SRC / 'CODE_REPAIRS.json', 'label-generation code repairs'))
    for n in ['common.py', 'evaluate.py', 'teacher_manifest.json', 'SF_runtime.json', 'WF_runtime.json', 'SF_data_complete.json', 'WF_data_complete.json']:
        add(ctx, SRC / n, 'label-generation code/record')
    cur = ctx.read[str(SRC / 'data.py')][0]; orig = ctx.read[str(SRC / 'source_history/data.py')][0]
    check(orig == reg['files_SHA256']['data.py'] == rep['data.py']['original_SHA256'], 'registered original data.py hash')
    check(cur == rep['data.py']['current_SHA256'], 'current data.py hash')
    check(ctx.read[str(SRC / 'plan.json')][0] == reg['files_SHA256']['plan.json'], 'plan.json hash')
    check(ctx.read[str(SRC / 'teacher_manifest.json')][0] == reg['files_SHA256']['teacher_manifest.json'], 'teacher_manifest hash')
    check(ctx.read[str(PART)][0] == reg['partition_SHA256'], 'sealed partition list hash')
    t_cur = (SRC / 'data.py').read_text(encoding='utf-8'); t_orig = (SRC / 'source_history/data.py').read_text(encoding='utf-8')
    lines_cur = find_lines(t_cur, BASELINE_NEEDLES); lines_orig = find_lines(t_orig, BASELINE_NEEDLES)
    # the two versions differ only in WF parity checks; the functions H reuses must be textually identical
    def block(t, names):
        ls = t.splitlines(); out = []
        for nm in names:
            s = [i for i, l in enumerate(ls) if l.startswith('def ' + nm + '(')]; check(len(s) == 1, nm)
            e = s[0] + 1
            while e < len(ls) and not ls[e].startswith('def '): e += 1
            out.append('\n'.join(ls[s[0]:e]))
        return out
    reused = ['metrics', 'mapping', 'modes_batch', 'gains_J']
    check(block(t_cur, reused) == block(t_orig, reused), 'reused functions differ between the two data.py versions')
    S['label_code'] = dict(current_data_py_sha256=cur, registered_original_data_py_sha256=orig,
                           used_for=dict(SF='source_history/data.py (process started from the registered original; REPRODUCE.md, CODE_REPAIRS.json)', WF='data.py (repaired version)'),
                           evidence_lines_current=lines_cur, evidence_lines_original=lines_orig,
                           reused_functions_identical_in_both_versions=reused,
                           gain_batch=ctx.plan['gain_batch'], batch_singleton_tolerance_m=ctx.plan['batch_singleton_tolerance_m'], repeat_tolerance=ctx.plan['repeat_tolerance'])
    S['stored_baseline'] = dict(
        file='data/{SF,WF}/{scene_id}/complete.json',
        top1_ADE_field='J0', minADE6_field_WF='baseline_metrics.minADE',
        batch_composition='single-element batch: modes_batch(ad,name,a,[baseline],sid), batch size 1 (WF with num_query=6)',
        swap_J1_field='gains.npz:J1 (WF minADE@6: gains.npz:minADE)',
        swap_batch_composition='consecutive row indices in batches of gain_batch=%d, last batch may be shorter' % ctx.plan['gain_batch'],
        code='J0: gains_J(...) of that forward; baseline_metrics: metrics(y0[0],labels) of the same forward; line numbers in evidence_lines_*')

    # ---------- models ----------
    tm = json.loads((SRC / 'teacher_manifest.json').read_text(encoding='utf-8')); S['models'] = {}
    pc1 = {}
    for name in MODELS:
        for line in add(ctx, PC1 / ('files_read_forward_%s.csv' % name), 'h_precount_v1 record').decode('utf-8').splitlines()[1:]:
            p, h = line.rsplit(',', 1); pc1[p] = h
    for n in ['precount.md', 'forward_check_SF.json', 'forward_check_WF.json']: add(ctx, PC1 / n, 'h_precount_v1 record')
    for n in ['precount_v2.md', 'counts.json', 'rank_matrix.csv', 'swap_repro_SF.json', 'swap_repro_WF.json', 'files_read_swap_repro_SF.csv', 'files_read_swap_repro_WF.csv', 'files_read_precount2.csv']:
        add(ctx, PC2 / n, 'h_precount_v2 record')
    for n in ['inventory.md', 'inventory.py', 'structure.json']: add(ctx, INV / n, 'h_inventory_v1 record')
    v2tm = [l.rsplit(',', 1)[1] for nm in MODELS for l in (PC2 / ('files_read_swap_repro_%s.csv' % nm)).read_text().splitlines() if l.startswith(str(SRC / 'teacher_manifest.json') + ',')]
    check(len(v2tm) == 2 and set(v2tm) == {ctx.read[str(SRC / 'teacher_manifest.json')][0]}, 'teacher_manifest hash differs from h_precount_v2 record')
    for name in MODELS:
        spec = tm['specs'][name]; root = Path(spec['project_root']); m = dict(project_root=str(root), source={})
        for key in ['checkpoint', 'vae_weights', 'z_stats']:
            if spec.get(key):
                add(ctx, spec[key], 'model %s %s' % (name, key)); h = ctx.read[spec[key]][0]
                exp = spec[dict(checkpoint='checkpoint_sha256', vae_weights='vae_sha256', z_stats='z_stats_sha256')[key]]
                check(h == exp, '%s %s hash differs from teacher_manifest' % (name, key))
                check(pc1.get(spec[key]) == h, '%s %s hash differs from h_precount_v1 record' % (name, key))
                m[key] = dict(path=spec[key], sha256=h, equals_teacher_manifest=True, equals_h_precount_v1_record=True)
        for rel, exp in spec['source_sha256'].items():
            add(ctx, root / rel, 'model %s source' % name); check(ctx.read[str(root / rel)][0] == exp, 'source changed ' + rel); m['source'][rel] = exp
        m['equals_h_precount_v2_adapter_check'] = 'h_precount_v2 loaded the same adapters, which assert these hashes against teacher_manifest.json; its recorded teacher_manifest SHA256 equals the current one'
        S['models'][name] = m
    cb = BASE / 'selector_selection_conditioned_v1/dev_vendor/cross_backbone'
    for f in sorted(os.listdir(cb)):
        if f.endswith('.py'): add(ctx, cb / f, 'adapter package source')

    # ---------- windows ----------
    c2 = json.loads((PC2 / 'counts.json').read_text()); S['windows'] = {}
    for name in MODELS:
        k = ctx.K[name]; W = ctx.swap_windows(name); agg = []; fields = set(); jdiff = 0.
        for w in W:
            sid = w['scene_id']; folder = SRC / 'data' / name / sid
            info = json.loads(add(ctx, folder / 'complete.json', 'window complete.json (tokens, J0, baseline_metrics)', sid)); fields |= set(info)
            check(info['scene_id'] == sid and info['model'] == name and info['group'] == w['group'] and info['N'] == w['N'] and info['K'] == k
                  and info['actions'] == w['actions'] and info['status'] == 'passed', 'complete.json ' + sid)
            for fn, role in [('native.npz', 'window native input arrays'), ('gains.npz', 'window gain matrix'), ('features0.npz', 'window features (columns 0,1 only)')]:
                add(ctx, folder / fn, role, sid); check(ctx.read[str(folder / fn)][0] == info['files'][fn], 'hash differs from complete.json: %s %s' % (sid, fn))
            if name == 'SF':
                add(ctx, folder / 'pools' / (sid + '.json'), 'SF pool metadata (agent_tokens)', sid); add(ctx, folder / 'pools' / (sid + '.npz'), 'SF pool arrays (dist2)', sid)
            j0 = info['J0']; bm = info['baseline_metrics']
            check(isinstance(j0, float) and math.isfinite(j0) and isinstance(bm['minADE'], float) and math.isfinite(bm['minADE']) and math.isfinite(bm['top1_ADE']), 'baseline fields ' + sid)
            check(bm['modes'] == (1 if name == 'SF' else 6), 'baseline modes ' + sid)
            jdiff = max(jdiff, abs(j0 - bm['top1_ADE']))
            check(isinstance(info['tokens'], list) and len(info['tokens']) == w['N'], 'tokens ' + sid)
            agg.append(sid + ':' + info['files']['gains.npz'])
        groups = {w['group'] for w in W}; tot = sum(w['actions'] for w in W)
        check(len(W) == EXPECT[name]['windows'] == c2[name]['swap_windows'], 'window count %s: %d' % (name, len(W)))
        check(len(groups) == EXPECT[name]['recordings'], 'recording count %s: %d' % (name, len(groups)))
        check(tot == EXPECT[name]['total_swaps'] == c2[name]['total_swaps'], 'swap total ' + name)
        dc = json.loads((SRC / ('%s_data_complete.json' % name)).read_text()); check(dc['passed'] and dc['actions'] == tot and dc['windows'] == 994, 'data_complete ' + name)
        S['windows'][name] = dict(swap_windows=len(W), recordings=len(groups), total_swaps=tot, window_id_field='directory name under data/%s/ (= scene_id), ascending string order' % name,
                                  complete_json_fields=sorted(fields), gain_matrix_aggregate_sha256=sha_bytes('\n'.join(agg).encode()),
                                  gain_matrix_aggregate_definition='sha256 of newline-joined "scene_id:sha256(gains.npz)" in window order',
                                  max_abs_J0_minus_baseline_metrics_top1_ADE=jdiff, equals_h_precount_v2=True)

    # ---------- Part A (lc_supplement_v1) inputs: m and top-m action lists under reconstructed scores ----------
    gate = json.loads(add(ctx, GAP / 'REPLAY_GATE.json', 'Part A: replay gate (score file hashes)'))
    add(ctx, GAP / 'run.py', 'Part A: top-m rule (components)')
    for n in ['report.md', 'precheck.md', 'STATUS.json', 'm1_fraction.csv', 'summary.csv', 'supplement.py', 'window_seed_rows.csv', 'input_files_sha256.csv']:
        add(ctx, LCS / n, 'Part A: lc_supplement_v1 output')
    check(gate['passed'] is True and len(gate['checkpoints']) == 90, 'REPLAY_GATE')
    rule = find_lines((GAP / 'run.py').read_text(encoding='utf-8'), dict(topm_rule="order=np.argsort(-np.asarray(score),kind='stable');a=int(order[0]);e=int(score[a]>0);m=max(1,(p*n+99)//100)", topm_set="top=d[order[:m]]"))
    check("r=gap.components(d,s,perc)" in (LCS / 'supplement.py').read_text(encoding='utf-8'), 'supplement.py does not call gap.components')
    lcs_in = {}
    for row in csv.DictReader(io.StringIO((LCS / 'input_files_sha256.csv').read_text(encoding='utf-8'))): lcs_in[row['path']] = row['sha256']
    seeds = list(ctx.plan['seeds']); bygroup = {g: f for f in range(5) for g in ctx.plan['outer_splits'][str(f)]['test']}
    check(set(bygroup) == ctx.groups, 'outer folds'); ck = {(c['model'], c['fold'], c['size'], c['seed']): c for c in gate['checkpoints']}
    rows = {}; total_rows = 0          # only the columns model,size,p,seed,scene_id,fold,n,m,a1 are used
    for r in csv.DictReader(io.StringIO((LCS / 'window_seed_rows.csv').read_text(encoding='utf-8'))):
        total_rows += 1
        if r['size'] == '64' and r['p'] == '5': rows[r['model'], r['scene_id'], int(r['seed'])] = (int(r['n']), int(r['m']), r['a1'], int(r['fold']))
    summ = {(r['model'], r['population']): r for r in csv.DictReader(io.StringIO((LCS / 'summary.csv').read_text(encoding='utf-8'))) if r['size'] == '64' and r['p'] == '5' and r['metric'] == 'U'}
    m1 = {r['model']: r for r in csv.DictReader(io.StringIO((LCS / 'm1_fraction.csv').read_text(encoding='utf-8'))) if r['size'] == '64' and r['p'] == '5'}
    (OUT / 'a_part').mkdir(); S['part_A'] = dict(rule_lines={'swap_gap_diagnostic_v1/run.py:%d' % v: k_ for k_, v in rule.items()}, total_rows_in_window_seed_rows=total_rows, models={})
    check(total_rows == 53676, 'window_seed_rows.csv row count')
    for name in MODELS:
        k = ctx.K[name]; W = ctx.swap_windows(name); wn = {w['scene_id']: w for w in W}; scores = {}
        for f in range(5):
            for seed in seeds:
                p = GAP / 'scores' / name / str(f) / '64' / ('%d.npz' % seed); b = add(ctx, p, 'Part A: reconstructed scores (64 groups)')
                check(ctx.read[str(p)][0] == ck[name, f, 64, seed]['score_file_SHA256'] == lcs_in[str(p)], 'score file hash ' + str(p))
                with np.load(io.BytesIO(b), allow_pickle=False) as z:
                    for sid in z.files:
                        check(sid in ctx.allow and bygroup[ctx.qgroup[sid]] == f, 'score key outside fold test windows'); scores[sid, seed] = z[sid]
        check(len(scores) == 994 * 3, 'score coverage ' + name)
        check(sum(1 for key in rows if key[0] == name) == 994 * 3, 'window-seed rows ' + name)
        n_arr = []; m_arr = []; fold_arr = []; off = [0]; flat = []; m1win = 0; mgt1 = 0; ws_swap = 0
        for sid in sorted(ctx.allow):
            n_w = wn[sid]['actions'] if sid in wn else 0
            for seed in seeds:
                s = np.asarray(scores[sid, seed]); rn, rm, ra1, rfold = rows[name, sid, seed]
                check(len(s) == n_w == rn and np.isfinite(s).all(), 'score length / n %s' % sid); check(rfold == bygroup[ctx.qgroup[sid]], 'fold ' + sid)
                if n_w == 0: check(rm == 0 and ra1 == '', 'm of no-swap window ' + sid); continue
                order = np.argsort(-np.asarray(s), kind='stable'); m = max(1, (5 * n_w + 99) // 100)      # run.py components(), p = 5
                check(m == rm, 'm differs from lc_supplement_v1 %s %d' % (sid, seed)); check(int(order[0]) == int(ra1), 'top-1 differs from lc_supplement_v1 %s %d' % (sid, seed))
                flat.append(order[:m].astype(np.int32)); off.append(off[-1] + m); ws_swap += 1
            if n_w:
                m = max(1, (5 * n_w + 99) // 100); n_arr.append(n_w); m_arr.append(m); fold_arr.append(bygroup[ctx.qgroup[sid]]); m1win += (m == 1); mgt1 += (m > 1)
        check(ws_swap == 3 * len(W) == int(summ[name, 'swap']['scene_seed_rows']), 'swap window-seed count ' + name)
        check(len(W) == int(summ[name, 'swap']['windows']) == int(m1[name]['swap_windows']), 'swap window count vs Part A ' + name)
        check(m1win == int(m1[name]['m1_windows']) and mgt1 == int(summ[name, 'swap_m_gt1']['windows']), 'm=1 / m>1 window counts vs Part A ' + name)
        check(int(summ[name, 'all']['scene_seed_rows']) == 2982 and int(summ[name, 'all']['windows']) == 994, 'all-window counts vs Part A ' + name)
        dst = new_output(OUT / 'a_part' / ('topm_64_p5_%s.npz' % name))
        np.savez(dst, scene_ids=np.array([w['scene_id'] for w in W]), seeds=np.array(seeds, np.int64), n=np.array(n_arr, np.int64), m=np.array(m_arr, np.int64),
                 fold=np.array(fold_arr, np.int64), top_offsets=np.array(off, np.int64), top_flat=np.concatenate(flat))
        S['part_A']['models'][name] = dict(window_seed_rows_64_p5=2982, swap_window_seed=ws_swap, swap_windows=len(W), m1_windows=int(m1win), m_gt1_windows=int(mgt1),
                                           score_files=15, derived_topm_file=str(dst), derived_topm_sha256=sha_file(dst),
                                           m_and_top1_equal_lc_supplement_rows=True, counts_equal_lc_supplement_summary_and_m1_fraction=True,
                                           identity_records_in_input=False,
                                           note='scores are stored per row index only (no agent identity); row index = gains.npz row index (equal lengths checked)')
    # ---------- manifest ----------
    entries = [dict(path=p, size=sz, sha256=h, role=ROLE.get(p, 'feature_index (N, K, actions)' if '/feature_index/' in p else 'other')) for p, (h, sz) in sorted(ctx.read.items())]
    own = [OUT / 'source/REGISTER_AS_RECEIVED.md', OUT / 'source/PROMPT_AS_RECEIVED.txt']
    entries += [dict(path=str(p), size=p.stat().st_size, sha256=sha_file(p), role='registration / prompt as received') for p in own]
    check(entries[-2]['sha256'] == '4e38ef3d05ae20ca880a94d25d4fb5145938b3966dc6ec0cbb20334a786d115b', 'registration hash')
    roles = {}
    for e in entries: roles[e['role']] = roles.get(e['role'], 0) + 1
    S.update(finished_utc=utc(), files=len(entries), files_by_role=roles, sealed_groups=20, development_groups=80, sealed_access=False, gain_values_parsed=False)
    write_json(out_manifest, dict(generated_utc=utc(), count=len(entries), entries=entries)); write_json(out_sum, S)
    print(json.dumps({k_: v for k_, v in S.items() if k_ != 'copies'}, ensure_ascii=False, indent=1))
    print('STEP1 OK', len(entries), 'files')


if __name__ == '__main__':
    main()
