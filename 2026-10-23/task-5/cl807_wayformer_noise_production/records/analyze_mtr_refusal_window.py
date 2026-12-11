"""Bound possible first-refusal windows using preserved raw rows, not a new probe."""
import json,statistics
from datetime import datetime,timedelta
from pathlib import Path

t=Path(__file__).resolve().parents[1]
p=t/'records/CL807_MTR_POST_REFUSAL_DIAG_R2_RAW.txt'
d=json.loads(next(r.split(' ',1)[1] for r in p.read_text(encoding='utf-8-sig').splitlines() if r.startswith('CL807_MTR_POST_REFUSAL_RAW ')))
meta=json.loads((t.parent/'cl471_wayformer_training/remote/ssh142_log/1964_10.2.15.142/meta.json').read_bytes())
start=datetime.fromisoformat(meta['start']).timestamp()
end=datetime.fromisoformat(meta['end']).timestamp()+1
offset=d['wall_now']-d['perf_counter_now']
rows=d['rows'];wall=[r['end_s']+offset for r in rows]
possible=[]
# Metadata has whole-second resolution and comes from the SSH host. The wall
# mapping assumes no wall/monotonic offset step; it is not the lost live sample.
for i in range(59,len(rows)-1):
    baseline_begin=max(start,wall[i])
    baseline_end=min(end-2,wall[i+1])
    if baseline_begin>=baseline_end:continue
    for j in range(i+1,len(rows)-1):
        compare_begin=max(baseline_begin+2,wall[j])
        compare_end=min(end,wall[j+1])
        if compare_begin>=compare_end:continue
        base=statistics.median(r['batch_s'] for r in rows[i-59:i+1])
        sample=rows[max(i+1,j-59):j+1]
        live=statistics.median(r['batch_s'] for r in sample)
        possible.append(dict(baseline_last_epoch=rows[i]['epoch'],baseline_last_batch=rows[i]['batch_idx'],
            baseline_last_end_s=rows[i]['end_s'],baseline_rows=60,baseline_median_batch_s=base,
            later_rows=len(sample),later_last_batch=rows[j]['batch_idx'],later_last_end_s=rows[j]['end_s'],
            later_median_batch_s=live,ratio=live/base,above_original_limit=live/base>1.10))
failing=[r for r in possible if r['above_original_limit']]
summary=dict(ssh_start=meta['start'],ssh_end=meta['end'],raw_rows=len(rows),
    diagnostic_at=d['at'],possible_pairs=len(possible),possible_refusal_pairs=failing,
    exact_live_window_saved=False,exact_live_ratio_known=False,
    assumption='Coarse one-second host timestamps and current server wall/perf mapping without intervening clock step; pairs are possible reconstructions, never a measured original probe window.',
    original_timing_window_can_use_fewer_than_60_rows_after_floor=True)
print('CL807_MTR_REFUSAL_RECONSTRUCTION',json.dumps(summary,sort_keys=True))
