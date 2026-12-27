"""CL1017-06: one summary of the 118 GPU1 measurement next to the 133 first hour, from the pulled result files.

Usage: python -B summarize_x118.py <results dir> <out .txt (new)>
<results dir> holds the files pulled from 118: job.log, compare.json, self_check.json, flips.json, run_timing.jsonl,
run_receipt.json, samples.txt. The 133 side: n0_entry/first_hour_01/job.log and run_copy/timing.jsonl, receipt.json.
Forward rates: all forwards of the three arms divided (a) by the summed 'model' seconds of timing.jsonl and (b) by the
run's wall time between RUN_START and RUN_END in job.log. Every number printed here is read from those files.
"""
import datetime, json, re, sys
from pathlib import Path

R, out = Path(sys.argv[1]), Path(sys.argv[2])
CP = Path(__file__).resolve().parents[2]
FH = CP / 'n0_entry/first_hour_01'
lines = []


def p(*a):
    lines.append(' '.join(str(x) for x in a))


def run_wall(log):
    t = {}
    for k in ('RUN_START', 'RUN_END'):
        m = re.search(r'^(\S+) ' + k, log, re.M)
        t[k] = datetime.datetime.fromisoformat(m.group(1))
    rc = re.search(r'RUN_END rc=(\d+)', log).group(1)
    return t['RUN_START'].isoformat(), t['RUN_END'].isoformat(), (t['RUN_END'] - t['RUN_START']).total_seconds(), rc


def rates(timing_path, wall):
    tl = [json.loads(x) for x in timing_path.read_text().splitlines() if x.strip()]
    arms = [t for t in tl if t['arm'] != 'window_setup']
    fw = sum(t['forwards'] for t in arms)
    model = sum(t['model'] for t in arms)
    return dict(windows=sum(t['arm'] == 'window_setup' for t in tl), forwards=fw, model_s=round(model, 3),
                forwards_per_model_s=round(fw / model, 3), forwards_per_wall_s=round(fw / wall, 3))


log118, log133 = (R / 'job.log').read_text(), (FH / 'job.log').read_text()
s118, e118, w118, rc118 = run_wall(log118)
s133, e133, w133, rc133 = run_wall(log133)
p('RUN_118', 'start', s118, 'end', e118, 'wall_s', w118, 'rc', rc118)
p('RUN_133', 'start', s133, 'end', e133, 'wall_s', w133, 'rc', rc133)
p('RATE_118', json.dumps(rates(R / 'run_timing.jsonl', w118)))
p('RATE_133', json.dumps(rates(FH / 'run_copy/timing.jsonl', w133)))
rc118_rec = json.loads((R / 'run_receipt.json').read_text())
p('RECEIPT_118 arms', json.dumps({k: v['rows'] for k, v in rc118_rec['arms'].items()}), 'n0_sha256', rc118_rec['n0_sha256'])
c = json.loads((R / 'compare.json').read_text())
p('CROSS', 'windows_compared', c['windows_compared'], 'checkpoint_match', c['checkpoint_match'], 'result', c['result'],
  'gate_R_partial', c['gate_R_partial'], 'gate_V_partial', c['gate_V_partial'], 'main_reproduces_ledger', c['main_reproduces_ledger'])
for a, v in c['arms'].items():
    p('CROSS_ARM', a, 'rows', v['rows'], 'bitwise_equal', v['bitwise_equal'], 'failing', v['failing'], 'max_abs_m', repr(v['max_abs_m']))
p('CROSS_NEGATIVES', json.dumps(c['negatives']), 'failure_entries', len(c['failures']))
f = json.loads((R / 'flips.json').read_text())
p('FLIPS', 'windows_read', f['windows_read'], 'input_digest_mismatch', len(f['input_digest_mismatch']), 'negative', f['negative_top_flip'],
  'ref_checkpoints', json.dumps(f['ref_checkpoints']), 'quantiles', json.dumps(f['quantiles']))
for a, v in f['arms'].items():
    p('FLIPS_ARM', a, 'rows', v['rows'], 'top_flips', v['top_flips'], 'bitwise_equal', v['bitwise_equal'],
      'over_1e-6_m', v['rows_over_1e-6_m'], 'over_1e-3_m', v['rows_over_1e-3_m'],
      'xy_q', json.dumps(v['max_abs_xy_m_quantiles']), 'scores_q', json.dumps(v['max_abs_scores_quantiles']))
s = json.loads((R / 'self_check.json').read_text())
t = s['arms']
p('SELF', 'windows_checked', s['windows_checked'], 'keys_ok', s['keys_ok'], 'negatives', json.dumps(s['negatives']))
p('SELF_V0', 'rows', t['V0']['rows'], 'bitwise_equal', t['V0']['bitwise_equal'], 'top_differs', t['V0']['top_differs'],
  'max_abs_xy_m', repr(t['V0']['max_abs_xy_m']), 'max_abs_scores', repr(t['V0']['max_abs_scores']))
p('SELF_R0', 'rows', t['R0']['rows'], 'bitwise_equal', t['R0']['bitwise_equal'], 'outside_tolerance', t['R0']['outside_tolerance'],
  'max_abs_xy_m', repr(t['R0']['max_abs_xy_m']))
for k in ('EPOCH08_BEFORE', 'EPOCH08_AFTER'):
    m = re.search(r'^' + k + r' (\{.*\})$', log118, re.M)
    v = json.loads(m.group(1)) if m else None
    p(k, 'epoch', v and v['epoch'], 'seconds', v and v['seconds'])
dfs = re.findall(r'^(/dev/\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\S+\s+(\S+)$', log118, re.M)
for dev, size, used, avail, mnt in dfs:
    p('DF', mnt, 'avail_B', avail)
g1 = [int(m.group(1)) for m in re.finditer(r'^GPU 1, \d+ %, (\d+) MiB', (R / 'samples.txt').read_text(), re.M)]
u0 = [int(m.group(1)) for m in re.finditer(r'^GPU 0, (\d+) %', (R / 'samples.txt').read_text(), re.M)]
p('SAMPLES', 'n', len(g1), 'gpu1_mem_MiB_max', max(g1) if g1 else None,
  'gpu0_util_mean', round(sum(u0) / len(u0), 1) if u0 else None)
body = '\n'.join(lines) + '\n'
with open(out, 'x', encoding='utf-8', newline='\n') as fh:
    fh.write(body)
print(body, end='')
