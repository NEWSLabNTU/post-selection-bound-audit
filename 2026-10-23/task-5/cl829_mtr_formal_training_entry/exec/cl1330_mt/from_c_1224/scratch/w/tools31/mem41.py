from pathlib import Path
p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md')
t = p.read_text('utf-8')
i = t.index('STATE 12-23 02:45')
t = t[:i] + r'''STATE 12-23 03:02 (merged delivery supp 2 + reply 03 + supp 04 + supp 05 + SUPP06 in ONE file, not delivered yet, target 12-23 12:00):
- SUPP06 (01:49, 42c587dc): per-window acted flags in each seed's private record (F_acted), unequal window lists give nothing pooled. "先改完再交".
- Programs FINAL since 03:01:37 (digests in records\PLAN_DIGEST_r10.txt, never edit): staged_r10, endpoint40 (9d1a7dc5), projection39 (416ae808), profile39, mtr_sink40, check_records40, check_extra40, run_*40, drive40, drive_big40; plan ACCEPTANCE_PLAN_r10.md (4830856d). All reviews done and applied (records\evidence_r10).
- FORMAL RUN r10 started 03:01:38 (w\tools31\formal10.sh, task biy952rvm; outputs records\r10, w\ff10.txt, w\ff10_big.txt), ends about 03:50. Trial of the same programs was clean (ff10_t2 81 of 81, refuse 403/0).
- Then: fill {{TSUM}}=19 {{TSTREAM}}=7 {{MB}}=1361 {{BIG}} (from records\r10\big*.txt) in body40.md, claims (claims30.py claims40.tsv > records\claims40.txt), assemble40.py w\review41.txt <draft = DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md>, gate_all.py with Python39, send file, closing message. Text source: w\tools31\body40.py writes body40.md. The delivery tells the coordinator: page B3 has to say that the pooled point is dropped too; the two files to rebind.
- 12-23 09:55 single look at 08 C runs by itself (task bhym01qkf, look08.py phaseC08_fin0955); then RUNBOOK_20261223_r2.md. 08B and both O_CERT go first.
'''
p.write_text(t, 'utf-8', newline='\n')
print(len(t))
