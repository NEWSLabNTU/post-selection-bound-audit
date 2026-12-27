from pathlib import Path
p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md')
t = p.read_text('utf-8')
i = t.index('STATE 12-23 01:48')
t = t[:i] + '''STATE 12-23 02:45 (merged delivery supp 2 + reply 03 + supp 04 + supp 05 + SUPP06 in ONE file, not delivered yet, target 12-23 12:00):
- SUPP06 (01:49, 42c587dc): per-window acted flags in each seed's private record (F_acted), unequal window lists give nothing pooled. "先改完再交".
- Final files to list separately in the delivery (path + SHA-256; the coordinator rebinds them on the registration page 275fcb66): projection39.py (416ae808) and endpoint40.py (digest changes until the formal run; never edit after delivery).
- Version 40: staged_r10, endpoint40, mtr_sink40, check_records40, check_extra40, SHAPES40, run_*40, run_acted40, run_big40, drive40, drive_big40; plan ACCEPTANCE_PLAN_r10.md; text body40.md + claims40.tsv + assemble40.py; review paragraph w\\\\review41.txt. Two reviews (wf_690f6e11-627) done and applied 02:41; second full trial ff10_t2 running; one short reader of the last changes (wf_e67db824-272) running.
- Next: trial clean -> w\\\\tools31\\\\diffs40.sh, formal10.sh (digests, run, records\\\\r10), evidence10.sh, claims, assemble, gate v6, deliver as DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md. The delivery must tell the coordinator: page B3 has to say that the pooled point is dropped too.
- Version 8 formal run (records\\\\r8) stays valid for rows that did not change; version 39 was never formally run.
- 12-23 09:55 single look at 08 C runs by itself (task bhym01qkf, look08.py phaseC08_fin0955); then RUNBOOK_20261223_r2.md. 08B and both O_CERT go first.
'''.replace('\\\\', '\\')
p.write_text(t, 'utf-8', newline='\n')
print(len(t))
