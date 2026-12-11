"""Summary and end-time estimates for NDPNet training from a progress118_ndp record (no server access).

Usage: python -B eta118_ndp.py <record name in records/>
Prints for each seed: listing, last epoch_end records of gpu_memory.jsonl, last ADAMW_UPDATED line, log tail;
the supervisor tail; train_seed.py processes with start time (btime + start_ticks / CLK_TCK).
Estimate for a running seed: rate = updates at the last ADAMW_UPDATED line / (log mtime - process start), which
counts start-up time in the rate (slightly pessimistic); remaining = 32 epochs x updates per epoch - updates.
32 epochs: cl991 outputs/TRAINING_ETA.txt line 1 ("epochs_done=28/32"). Updates per epoch from the record's own
epoch_end rows (optimizer_updates / formal_epochs_completed). Estimates only.
"""
import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE.parent / 'records' / sys.argv[1]).read_text(encoding='utf-8')
line = next(x for x in text.splitlines() if x.startswith('PROGRESS ') or x.startswith('STDOUT PROGRESS '))
p = json.loads(line[line.index('PROGRESS ') + len('PROGRESS '):])
now = datetime.datetime.fromisoformat(p['server_time'])
btime = int(p['btime'].split()[1])
tz = now.tzinfo
print('server now', now.isoformat(timespec='seconds'))
print('root listing (last 15 by mtime):')
for row in p['root_listing'][-15:]:
    print('  ', row)
print('supervisor tail (last 1500 chars):')
print(p['supervisor_tail'][-1500:])
starts = {}
for pr in p['processes']:
    st = datetime.datetime.fromtimestamp(btime + pr['start_ticks'] / p['clk_tck'], tz)
    cpu_h = (pr['utime'] + pr['stime']) / p['clk_tck'] / 3600
    print(f"process {pr['pid']} ppid {pr['ppid']} started {st.isoformat(timespec='seconds')} cpu {cpu_h:.2f} h argv "
          + json.dumps(pr['argv'])[:600])
    seed_args = [a for a in pr['argv'] if re.fullmatch(r'2026100[678]', a)]
    if seed_args:
        starts.setdefault(seed_args[0], []).append(st)
for seed in ('20261006', '20261007'):
    rec = p.get(seed, {})
    print(f'=== seed {seed}')
    lst = rec.get('listing')
    if lst == 'ABSENT' or lst is None:
        print('  listing ABSENT')
    else:
        for row in lst[-12:]:
            print('  ', row)
    ends = [r for r in rec.get('gpu_memory', []) if r.get('event') == 'epoch_end']
    print(f"  gpu_memory mtime {rec.get('gpu_memory_mtime')}; epoch_end rows {len(ends)}")
    for r in ends[-3:]:
        print('   ', {k: r.get(k) for k in ('formal_epochs_completed', 'optimizer_updates', 'microbatch_in_epoch',
                                         'peak_reserved_GiB', 'gpu_uuid')})
    lg = rec.get('log')
    if not lg:
        print('  log ABSENT')
        continue
    print(f"  log mtime {lg['mtime']} bytes {lg['bytes']}; last update {lg['last_update']}")
    print('  log tail (last 700 chars):', json.dumps(lg['tail'][-700:], ensure_ascii=False))
    if not ends or not lg['last_update'] or seed not in starts:
        continue
    per_epoch = ends[-1]['optimizer_updates'] / ends[-1]['formal_epochs_completed']
    total = 32 * per_epoch
    upd = json.loads(lg['last_update'][0])['updates']
    t_upd = datetime.datetime.fromisoformat(lg['mtime'])
    st = min(starts[seed])
    rate = upd / (t_upd - st).total_seconds()
    left = total - upd
    end = t_upd + datetime.timedelta(seconds=left / rate)
    print(f'  updates/epoch {per_epoch:.1f}; total {total:.0f}; at last update line {upd:,} '
          f'({upd / total * 100:.1f}%, epoch {upd / per_epoch:.2f} of 32)')
    print(f'  rate since process start {st.isoformat(timespec="minutes")}: {rate * 3600:.0f} updates/h '
          f'= {per_epoch / rate / 3600:.3f} h/epoch; {left:,.0f} updates left ~ {left / rate / 3600:.1f} h '
          f'-> end ~{end.isoformat(timespec="minutes")} (estimate)')
