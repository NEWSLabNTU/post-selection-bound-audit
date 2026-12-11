"""Diagnostic for the two differing items of records/s18_rederive_agents_1.txt.  Raw values only; judges nothing."""
import pathlib
import re
H = pathlib.Path(__file__).resolve().parent.parent
alarm = (H / 'checks/s18_watch_alarm_v3.py').read_text(encoding='utf-8').splitlines()
for i, x in enumerate(alarm, 1):
    if 'STALE' in x or '1320' in x:
        print('ALARM %d: %s' % (i, x))
es = (H / 'entry/entry_samples.py').read_text(encoding='utf-8').splitlines()
for i in range(83, 121):
    print('ENTRY_SAMPLES %d: %s' % (i, es[i - 1]))
