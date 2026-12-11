# CL221 §3.2 machine check (CL182 -> CL183). Reads only CL182 local outputs, the access log, and the SHA list.
import json, os, re
T5 = r'D:\Codex\2026-10-23\task-5'; B = os.path.join(T5, 'cl182_seed1_scoring_store_b6'); R = os.path.join(B, 'results')
P = os.path.join(R, 'r241', 'posthoc')
J = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
res = {}
res['1_report_and_sums'] = os.path.isfile(os.path.join(B, 'REPORT_CL182.md')) and os.path.isfile(os.path.join(B, 'SHA256SUMS_CL182.txt'))
c = J(R, 'step2_consistency.json')
res['2_consistency_vs_CL181'] = c['ok'] is True and c['windows'] == 795 and max(c['per_window_max_abs_diff_mm'].values()) <= 1e-9 and all(c[f]['abs_diff'] <= 1e-9 for f in ('J_S0_mm', 'minADE_S0_mm'))
s = J(P, 'store', 'store_check.json')
res['3_store_vs_actions_and_ledger'] = s['ok'] is True and not any(s['values_not_equal'].values()) and s['identity_mismatch_windows'] == 0 and s['fingerprint_mismatch_actions'] == 0
g = [J(P, f) for f in ('gate_s2.json', 'gate_s3_A.json', 'gate_s3_B.json')]
rec = all(J(P, 's1', '%s_%s' % (sc, M), 'out', 'RUN_CHECKS.json')['reconcile']['ok'] is True for sc in ('cl155', 'cl158') for M in 'AB')
wr = all(J(P, 's1', '%s_%s.wrap.json' % (sc, M))['replay']['problems'] == [] for sc in ('cl155', 'cl158') for M in 'AB')
st = open(os.path.join(P, 'stage.rc')).read()
res['4_2b_wrapper_tests_and_reconcile'] = all(x['ok'] for x in g) and rec and wr and 'all_done=1' in st and all(('s1_%s_%s_rc=0' % (sc, M)) in st for sc in ('cl155', 'cl158') for M in 'AB')
b6st = open(os.path.join(R, 'r241', 'b6', 'stage.rc')).read(); b6sha = open(os.path.join(R, 'r241', 'b6', 'runs.sha256')).read().split()
b6s = J(R, 'r241', 'b6', 'run1', 'SUMMARY.json')
log = open(os.path.join(T5, 'cl149_seed2_usability_gate', 'DEV_TRUTH_ACCESS_LOG.md'), encoding='utf-8').read()
res['5_b6_identical_reconcile_two_entries'] = ('cmp_rc=0' in b6st and 'run1_rc=0' in b6st and 'run2_rc=0' in b6st and b6sha[0] == b6sha[2] and b6sha[4] == b6sha[6]
    and b6s['reconcile_ego_vs_window_table']['ok'] is True and '## 第 23 条（CL182 B6 第 1 次运行，种子 1）' in log and '## 第 24 条（CL182 B6 第 2 次运行，种子 1）' in log)
sums = open(os.path.join(B, 'SHA256SUMS_CL182.txt'), encoding='utf-8').read().splitlines()
K = '/home/thsxw/cl131/formal_s20261006/cl182/'
five = ['scoring/out/actions.csv', 'scoring/out/windows.csv', 'desc/out/window_quantities.csv', 'posthoc/store/store_s1.npz', 'b6/run1/records.csv']
counts = {p: sum(1 for l in sums if l.split('  ', 1)[-1] == K + p) for p in five}
res['6_five_241_entries_counts'] = counts
res['6_five_241_entries_exactly_once'] = all(v == 1 for v in counts.values())
need = ['## 第 20 条（CL182 打分，种子 1）', '## 第 21 条（CL182 描述量，种子 1）', '## 第 22 条（CL182 逐动作存储，种子 1）',
        '## 第 23 条（CL182 B6 第 1 次运行，种子 1）', '## 第 24 条（CL182 B6 第 2 次运行，种子 1）']
res['7_every_truth_read_logged'] = all(n in log for n in need)
res['HANDOFF_3_2'] = all(v for k, v in res.items() if k != '6_five_241_entries_counts')
print(json.dumps(res, indent=1, ensure_ascii=False))
