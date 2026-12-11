"""CL471 supp03: per-step means (first 20 dropped), loss every 50 steps, sampler records, steps per epoch, memory peaks, for one run root."""
import glob, json, math, os, statistics as st, struct, sys
root, tag = sys.argv[1], sys.argv[2]
rd = glob.glob(root + '/runs/*/')[0]
def rows(p): return [json.loads(l) for l in open(p)] if os.path.exists(p) else []
out = {'tag': tag, 'run_dir': rd, 'ranks': {}}
for r in (0, 1):
    t = rows(rd + 'timing_rank%d.jsonl' % r)
    if not t:
        continue
    s = rows(rd + 'step_log_rank%d.jsonl' % r)
    ev = rows(rd + ('run_events.jsonl' if r == 0 else 'run_events_rank%d.jsonl' % r))
    tt = t[20:]
    it = [x['before_batch_s'] + x['batch_s'] for x in tt]
    loss = [struct.unpack('<f', bytes.fromhex(x['loss_hex']))[0] for x in s]
    per_epoch = {}
    for x in t:
        per_epoch[x['epoch']] = max(per_epoch.get(x['epoch'], 0), x['batch_idx'] + 1)
    out['ranks'][r] = {'steps': len(t), 'mean_iter_s_after20': st.mean(it), 'median_iter_s_after20': st.median(it),
                       'mean_before_batch_s': st.mean(x['before_batch_s'] for x in tt), 'mean_batch_s': st.mean(x['batch_s'] for x in tt),
                       'waits_over_0p5': sum(1 for x in tt if x['before_batch_s'] > 0.5),
                       'batches_per_epoch_seen': per_epoch, 'samples_per_step_first': t[0]['samples'], 'samples_last_of_epoch1': [x['samples'] for x in t if x['epoch'] == 1][-1],
                       'loss_all_finite': all(math.isfinite(v) for v in loss),
                       'loss_mean_per_50': [round(st.mean(loss[i:i + 50]), 4) for i in range(0, len(loss), 50)],
                       'sampler_record': [e for e in ev if e.get('kind') == 'sampler_record'],
                       'gpu_memory_peak': [e for e in ev if e.get('kind') == 'gpu_memory_peak'],
                       'final_checkpoint': [e for e in ev if e.get('kind') == 'final_checkpoint']}
if len(out['ranks']) == 2:
    l0 = [struct.unpack('<f', bytes.fromhex(x['loss_hex']))[0] for x in rows(rd + 'step_log_rank0.jsonl')]
    l1 = [struct.unpack('<f', bytes.fromhex(x['loss_hex']))[0] for x in rows(rd + 'step_log_rank1.jsonl')]
    g = [(a + b) / 2 for a, b in zip(l0, l1)]
    out['global_loss_mean_per_50'] = [round(st.mean(g[i:i + 50]), 4) for i in range(0, len(g), 50)]
print('METRICS ' + json.dumps(out, default=str))
