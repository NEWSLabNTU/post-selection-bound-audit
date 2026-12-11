"""CL471: per-step means from the entry's timing_rank0.jsonl (before_batch_s = time since the previous batch ended, batch_s = the step), first 20 dropped."""
import glob, json, statistics as st, sys
for root in sys.argv[1:]:
    f = glob.glob(root + '/runs/*/timing_rank0.jsonl')[0]
    rows = [json.loads(l) for l in open(f)]
    t = rows[20:]
    it = [r['before_batch_s'] + r['batch_s'] for r in t]
    print('TIMING ' + json.dumps({'root': root, 'steps': len(rows), 'mean_iter_s_after20': st.mean(it), 'median_iter_s_after20': st.median(it),
          'mean_before_batch_s': st.mean(r['before_batch_s'] for r in t), 'mean_batch_s': st.mean(r['batch_s'] for r in t),
          'waits_over_0p5': sum(1 for r in t if r['before_batch_s'] > 0.5), 'waits_over_0p5_sum_s': sum(r['before_batch_s'] for r in t if r['before_batch_s'] > 0.5)}))
