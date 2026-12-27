"""The memory after the delivery of 11:04."""
from pathlib import Path

M = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
f = M / 'mtr-womd-codex-seat-takeover-20261222.md'
t = f.read_text('utf-8').rstrip('\n')
t += '''

**12-26 11:05, after the block above: total delivery DONE.** `X\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md` 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec, gate PASS, never rewrite or deliver again (the copy without r2 was refused by the gate and never sent). Builder 62, draft r6.
- MEASURED hours of one seed on the real ledgers (made-up truth): 12-25 without a brake 06 75 min, 07 90, 08 152; 12-26 two sets at once 241. Start to F_product: 57, 76, 96, 181 min. Use these, not the estimate of 12-24.
- The gate opens no file whose name holds "truth": cite the digest record instead.
- Kept on 241, delete nothing: /mnt/evo/thsxw/cl1346_pre06_a01 and _b01, 0.7 GB each.
- Next: mainline judges -> first-read ruling -> `W\\fill_ruling44.py` with candidate r4, place the other signed papers, code, watch, spare folder, P check, label-free pass, report the two largest distances (stored units: 1e-9 / 1e-12), 06 ALONE. Response table waits for the shared code's path.
'''
f.write_text(t, 'utf-8', newline='\n')
p = M / 'MEMORY.md'
s = p.read_text('utf-8')
a = 'total delivery being gated in first_read_pre06; next the first-read ruling'
assert s.count(a) == 1
p.write_text(s.replace(a, 'total delivery 104ce8a1 DONE 11:04 (never again); next: mainline judges, then the first-read ruling'), 'utf-8', newline='\n')
print('done')
