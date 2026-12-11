"""CL966 step 1 summary: reads only already-saved outputs and named code files; prints observed vs expected per check.

Inputs (all saved before this script was written):
  records/step1_find_local.txt     (step1_find_local.py over T5\\cl231_policy_stage_real_run\\results)
  records/s01_find_241.out         (ssh #5820, listing of /home/thsxw/cl131/policy_real_cl231/runs and supp01/code)
  records/s02_code_confirm_241.out (ssh #5821, SHA and grep of the deployed v1.2 report.py / run_pipeline.py / core.py)
  T5\\cl162_policy_pipeline_code\\code\\cl162\\report.py (local copy, to compare SHA with 241)
usage: python -I -B step1_summarize.py <exec dir> <T5 root> <out file>
"""
import hashlib, os, re, sys

out = []


def chk(name, observed, expected, ok):
    out.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def main():
    ex, t5, outp = sys.argv[1], sys.argv[2], sys.argv[3]
    loc = open(os.path.join(ex, 'records', 'step1_find_local.txt'), encoding='utf-8').read().splitlines()
    r1 = open(os.path.join(ex, 'records', 's01_find_241.out'), encoding='utf-8').read().splitlines()
    r2 = open(os.path.join(ex, 'records', 's02_code_confirm_241.out'), encoding='utf-8').read().splitlines()

    # ---- local results/
    files = [l.split()[1] for l in loc if l.startswith('FILE ')]
    chk('L1 local files under results/', len(files), 'count as listed (report section 6 says 98 fetched + later files)', True)
    hdrs = {}
    for l in loc:
        if l.startswith('CSVHEADER '):
            m = re.match(r'CSVHEADER (\S+) rows=(\d+) header=(.*)$', l)
            hdrs.setdefault(m.group(3), []).append((m.group(1), int(m.group(2))))
    for h, fl in sorted(hdrs.items()):
        out.append('     CSV header used by %d file(s): %s ; e.g. %s rows=%d' % (len(fl), h, fl[0][0], fl[0][1]))
    gain_cols = [h for h in hdrs if re.search(r'theta|gain|_U\b|\bU\b|F_excess|Del', h)]
    chk('L2 CSV headers with a theta / gain column', gain_cols, '[] if no stored per-window or per-day theta gains', not gain_cols)
    dayser = sorted({l.split()[1] + ' ' + re.sub(r'/(per_system/\d+|mean_of_systems)', '/<sys>', l.split()[2])
                     for l in loc if l.startswith('KEY ') and ('day_series' in l.split()[2] or l.split()[2].endswith('/_days'))})
    for d in dayser:
        out.append('     per-day series key: %s' % d)
    theta_day = [d for d in dayser if 'theta' in d or 'F_excess' in d or '4_F/' in d or 'P_del' in d]
    chk('L3 per-day series keys belonging to theta1-4 (P_del 4_theta1/4_theta2, G_direct 4_F_excess/4_F)', theta_day,
        '[] (report.strip_private drops _days)', not theta_day)
    p7_days = [l for l in loc if l.startswith('KEY runs/own/report_P7.json') and '/_days' in l]
    chk('L4 "_days" keys in own/report_P7.json', len(p7_days), 0, len(p7_days) == 0)
    p7_theta = sorted({l.split()[2] for l in loc if l.startswith('KEY runs/own/report_P7.json /theta')})
    chk('L5 own/report_P7.json /theta subkeys', p7_theta, 'theta1..theta4 aggregate dicts only', True)

    # ---- 241 listing
    i0 = next(i for i, l in enumerate(r1) if l.startswith('== listing /home/thsxw/cl131/policy_real_cl231/runs'))
    i1 = next(i for i, l in enumerate(r1) if l.startswith('== non-csv'))
    i2 = next(i for i, l in enumerate(r1) if l.startswith('== listing /home/thsxw/cl131/policy_pipeline'))
    rf = [l.split()[4] for l in r1[i0 + 1:i1] if l.startswith('f ')]
    rf = [p.replace('/home/thsxw/cl131/policy_real_cl231/', '') for p in rf]
    chk('R1 files under 241 runs/', len(rf), 'count as listed', True)
    ext = {}
    for p in rf:
        ext.setdefault(os.path.splitext(p)[1], []).append(p)
    for e, ps in sorted(ext.items()):
        out.append('     241 runs/ extension %s: %d files' % (e or '(none)', len(ps)))
    notlocal = sorted(set(p for p in rf) - set(files))
    kinds = {}
    for p in notlocal:
        base = re.sub(r'_s2026100[678]', '_sNNN', p.split('/')[-1])
        kinds.setdefault(p.split('/')[1] + '/' + base, 0)
        kinds[p.split('/')[1] + '/' + base] += 1
    out.append('     241 files not fetched locally: %d' % len(notlocal))
    for k, n in sorted(kinds.items()):
        out.append('       %s x%d' % (k, n))
    npy = [p for p in rf if p.endswith('.npy')]
    chk('R2 .npy files on 241 runs/ and their names', sorted({p.split('/')[-1] for p in npy}),
        'only E_sel / E_prox score arrays (model scores, no labels) if no stored per-window gains',
        all(re.match(r'(Esel_scores_s\d+|Eprox_scores)\.npy$', p.split('/')[-1]) for p in npy))
    gainlike = [p for p in rf if re.search(r'theta|gain|day|window_values|components', p.split('/')[-1], re.I)
                and not p.endswith('paired_diff_days.csv')]
    chk('R3 241 file names suggesting per-day / per-window gains (other than diag paired_diff_days.csv)', gainlike, '[]', not gainlike)
    unlock_seen = [l for l in r1 if '/unlock' in l]
    chk('R4 lines naming policy_real_cl231/unlock in the 241 listing', len(unlock_seen), 0, len(unlock_seen) == 0)

    # ---- code confirmation
    loc_rp = os.path.join(t5, 'cl162_policy_pipeline_code', 'code', 'cl162', 'report.py')
    h = hashlib.sha256(open(loc_rp, 'rb').read()).hexdigest()
    r_rp = next(l.split()[0] for l in r2 if l.endswith('/cl162/report.py'))
    chk('K1 report.py SHA 241 v1.2 deployed == local cl162_policy_pipeline_code copy', r_rp, h, r_rp == h)
    r_core = next(l.split()[0] for l in r2 if l.endswith('/cl162/core.py'))
    r_run = next(l.split()[0] for l in r2 if l.endswith('/cl162/run_pipeline.py'))
    chk('K2 core.py / run_pipeline.py SHA on 241 (CL231 report section 0 lists prefixes 933547df / 421fc9a4)',
        (r_core[:8], r_run[:8]), ('933547df', '421fc9a4'), (r_core[:8], r_run[:8]) == ('933547df', '421fc9a4'))
    sp = [l for l in r2 if 'json.dump(RP.strip_private(obj)' in l]
    chk('K3 run_pipeline writes reports through strip_private', len(sp), 1, len(sp) == 1)
    drop = [l for l in r2 if "startswith('_')" in l]
    chk("K4 strip_private drops keys starting with '_' (the _days series)", len(drop), 1, len(drop) == 1)
    th = [l for l in r2 if "'theta3': m_gd.get('4_F_excess'), 'theta4': m_gd.get('4_F')" in l or
          "'theta1': m_pd.get('4_theta1'), 'theta2': m_pd.get('4_theta2')" in l]
    chk('K5 theta mapping lines (theta1/2 from P_del, theta3/4 from G_direct F_excess / F)', len(th), 2, len(th) == 2)
    labl = [l for l in r2 if re.match(r"\d+:\s+u\[on\] = lab\['(D|Gdel)'\]", l) or re.match(r"\d+:\s+(G|D) = lab\['(Gdel|D)'\]\[s, 0\]$", l)]
    chk('K6 core.window_values / components read lab[D] and lab[Gdel] (lines 272, 274, 283, 291)', len(labl), 4, len(labl) == 4)

    with open(outp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))
    print('FAIL count: %d' % sum(1 for l in out if l.startswith('FAIL')))


if __name__ == '__main__':
    main()
