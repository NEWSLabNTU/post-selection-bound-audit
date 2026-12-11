"""CL580: re-derive, by this saved script, what the delivery takes from the tables agent.  Fixed before its run.  Named files only."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
bad, n = [], [0]


def item(name, ok, seen=''):
    n[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:240]))
    if not ok:
        bad.append(name)


def text(rel):
    return (H / rel).read_text(encoding='utf-8', errors='replace')


CLAIMED = {'records/s20_count_table_final.md': '561f6cee53a155c57cb8c4dbc590da5c539ef4d717c757b25fbfb23bdd499265',
           'records/s20_step_table_final.md': 'd2461873ee4d5b94e4e8acb676d848451f30d0429b00fca4a5f2696a8a8bdfb7',
           'records/s20_prereqs_final.md': '65e74151488a8a122b95e2a1883754471970d77cf33a2d262879e1fbcc99e76e',
           'checks/s20_verify_final_tables_v1.py': '98a0aafeeb4e0a5be065042cdbf780cc571ae69e443798bcea407bef7bcd016b',
           'records/s20_verify_final_tables_1.txt': '7c860027c54f883bb1b1bbd852079f7e231a6c315a073d60be61e474a2936ae6'}
for rel, want in CLAIMED.items():
    got = hashlib.sha256((H / rel).read_bytes()).hexdigest() if (H / rel).is_file() else 'absent'
    item('sha %s' % rel, got == want, got[:16])
m = re.search(r'([0-9a-f]{64})\s+\*?\S*s20_verify_final_tables_v1\.py', text('records/s20_verify_final_tables_v1.sha256'))
item('the agent fixed its check before running it', bool(m) and m.group(1) == CLAIMED['checks/s20_verify_final_tables_v1.py'])
item('check v2 on the same tables: 0 differences', text('records/s20_verify_final_tables_2.txt').rstrip().endswith(
    'FINAL_TABLES citations=1058 fragments=1212 events=223 differences=0'))
step, count, pre = text('records/s20_step_table_final.md'), text('records/s20_count_table_final.md'), text('records/s20_prereqs_final.md')
item('release r5 is the release of the step table, r4 is not', 'release_hold_r5.sh' in step and 'release_hold_r4.sh' not in step.replace('records\\s20_r4_r5_release_hold_r5.sh.diff', ''))
item('watcher v5.4 with --probe-sha256 and alarm v3.1 in the step table', 'watch_v5_4.py' in step and '--probe-sha256' in step and 's19_watch_alarm_v3_1.py' in step)
item('the row before S1: a W0 row naming ARMED', any(x.startswith('| W0 |') and 'ARMED' in x for x in step.splitlines()))
item('pre-switch judge v2 in the step table', 's20_preswitch_judge_v2.py' in step)
item('no leftover unchecked mark (not counting 等待核对 / 等待与)', not re.search('(?<!等)(待核|待与)', step + count + pre))
item('sections 4 and 5 answers in the step table (K1, K2 cite the alarm exits and state_stale)', all(x in step for x in (':344', ':363', 'state_stale', 'unreadable_twice')))
item('CL570 additions kept (193 GB, ALARM_V3_1-7 or ALARM_V3-9 recovery, K1 tempfile row)', '193' in step and ('ALARM_V3-9' in step or 'ALARM_V3_1-7' in step)
     and any(x.startswith('| K1 |') for x in step.splitlines()))
print('REDERIVE_TABLES items=%d differences=%d %s' % (n[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
