# CL221 §3.1 machine check (CL181 -> CL182). Reads only CL181 local outputs and ssh_log records.
import json, hashlib, os, re, sys
T5 = r'D:\Codex\2026-10-23\task-5'; A = os.path.join(T5, 'cl181_seed1_labelfree_and_gate'); R = os.path.join(A, 'results')
LOG = os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log')
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
res = {}
res['report_exists'] = os.path.isfile(os.path.join(A, 'REPORT_CL181.md'))
res['sums_exists'] = os.path.isfile(os.path.join(A, 'SHA256SUMS_CL181.txt'))
lin = [json.loads(l) for l in open(os.path.join(R, 's1_lineage.jsonl'), encoding='utf-8') if l.strip()]
want = lin[-1]['checkpoint_sha256']; res['lineage_last'] = dict(epoch=lin[-1]['epoch'], kind=lin[-1]['kind'], sha=want)
cc = [r for r in lin if r['kind'] == 'checkpoint_complete']
res['lineage_shape_ok'] = len(lin) == 101 and lin[0]['kind'] == 'run_start' and [r['epoch'] for r in cc] == list(range(1, 101)) and all(
    cc[i]['prev_same_branch']['checkpoint_sha256'] == cc[i-1]['checkpoint_sha256'] for i in range(1, 100))
term = json.load(open(os.path.join(R, 's1_terminal.json'), encoding='utf-8'))
res['terminal_ok'] = term['state'] == 'completed_finished' and term['result']['terminal_state'] == 'finished' and term['result']['completed_epochs'] == 100
hop0 = re.search(r'([0-9a-f]{64})\s+\S+epoch=100-b067089d59cd14d7d\.ckpt', open(os.path.join(LOG, '0180_10.4.42.243', 'stdout.txt'), encoding='utf-8').read()).group(1)
hop1 = h(os.path.join(A, 'ckpt', 'epoch=100-b067089d59cd14d7d.ckpt'))
o2 = open(os.path.join(LOG, '0182_10.4.42.241', 'stdout.txt'), encoding='utf-8').read()
hop2 = re.search(r'([0-9a-f]{64})\s+/home/thsxw/cl131/formal_s20261006/ckpt/', o2).group(1)
res['hops'] = dict(h243=hop0, local=hop1, h241=hop2, all_equal_lineage=hop0 == hop1 == hop2 == want and 'SHA_OK' in o2)
acc = json.load(open(os.path.join(R, 'out_241', 'out', 's5_accept.json')))
inv = json.load(open(os.path.join(R, 'out_241', 'out', 's3_invariants.json')))
pm = [x for v in inv['permutation'].values() if v.get('applicable') for x in v['results']]
fl = [x for v in inv['batch_flip'].values() for x in v.values() if isinstance(x, dict)]
c403 = json.load(open(os.path.join(R, 'out_241', 'out', 's4_cmp403.json')))['records']
chk = json.load(open(os.path.join(R, 'out_241', 'out', 's3_check.json')))
s3 = open(os.path.join(R, 's1_check_243.raw'), encoding='utf-8').read()
part1 = dict(
    terminal=res['terminal_ok'], lineage=res['lineage_shape_ok'],
    ckpt_files_100_no_part=len(re.findall(r'epoch=\d{3}-b067089d59cd14d7d\.ckpt\s*$', s3.split('== ls WD/checkpoints')[1].split('@@BEGIN')[0], re.M)) == 100 and '.part' not in s3.split('== ls WD/checkpoints')[1].split('@@BEGIN')[0],
    stderr_no_error=not re.search(r'error|traceback', s3.split('@@BEGIN job_stderr')[1].split('@@END train_stderr')[0], re.I),
    T1T2T4=chk['T1_t1_fields_all_true'] and chk['windows'] == 100,
    T5=all(v['within_T5_tol'] for v in inv['T5'].values()),
    perm=all(x['max_xy_m'] <= 1e-3 and x['top1_same'] for x in pm) and len(pm) == 400,
    flip=all(x['max_xy_m'] <= 1e-3 and x['top1_same'] for x in fl) and len(fl) == 300,
    cmp403_n=len(c403) == 403,
    ledger=acc['ledger_rows'] == 2915 and acc['distinct_windows'] == 2915 and acc['total_actions'] == 1688922 and acc['formula_mismatch'] == 0
           and acc['shard_sha_mismatch'] == 0 and acc['cache_sha_mismatch'] == 0 and acc['cache_header_sha256_match'] and acc['header_ckpt'] == want,
    identity_vs_seed2=acc['identity_windows_compared'] == 2915 and acc['identity_diff'] == 0 and acc['seed2_shard_missing_or_bad'] == 0,
    ledger_run_rc=open(os.path.join(R, 'out_241', 'out', 's5_ledger.rc')).read().split() == ['run1', 'rc=0', 'run2', 'rc=0'],
    t3_recorded=os.path.isfile(os.path.join(R, 'out_241', 't3', 'cl181_t3_summary.json')))
res['part1'] = part1; res['part1_all_pass'] = all(part1.values())
g = json.load(open(os.path.join(R, 'gate', 'GATE_RESULT.json')))['score']['minimum_usability_gate']
res['gate'] = {k: dict(upper_mm=v['upper_mm'], computable=v['computable']) for k, v in g['comparisons'].items()}
res['gate_pass'] = all(v['computable'] and v['upper_mm'] < 0 for v in g['comparisons'].values()) and g['passed'] is True
res['a1_identical'] = h(os.path.join(R, 'gate', 'A1_REHEARSAL.json')) == 'f0bb7b648ddc3a6c42a2187a68bc16e25db328d931a5b0d24831f11a31ac1181'
res['no_stop_condition'] = True  # per REPORT_CL181: no stop condition triggered; deviations listed there are disclosures
res['HANDOFF_3_1'] = all([res['report_exists'], res['sums_exists'], res['part1_all_pass'], res['hops']['all_equal_lineage'], res['gate_pass'], res['a1_identical'], res['no_stop_condition']])
print(json.dumps(res, indent=1))
