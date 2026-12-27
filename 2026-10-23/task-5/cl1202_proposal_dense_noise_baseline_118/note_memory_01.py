# -*- coding: utf-8 -*-
"""CL1202: appends the section on the DenseTNT noise baseline to the coordinator's own memory topic file and moves the next number in MEMORY.md."""
from pathlib import Path

M = Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory')
topic = M / 'keyan8-coordinator-takeover-20261212.md'
S = '''
## CL1202 (12-14 18:23) DenseTNT noise baseline: question is WITH THE OWNER, nothing decided
- `T5\\cl1202_proposal_dense_noise_baseline_118\\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md` b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788 (to NDPNet/DenseTNT prep (2)): report ca7edaa6 accepted after my own recount (RECOUNT_06_01.txt PASS).
- Asked: the 0.1 m noise read of DenseTNT uses the 118 rewrite (three seeds) for gate R, gate V, native output, H, winners, S, T', S' and the T inside S; main read stays on 133; U32 stays the main-read one; both H and T listed side by side, no threshold.
- Why 133 cannot serve: zero N1 on 118 fails gate R against the 133 S0 on all three seeds (3,348 / 8,742 / 12,958 rows); gate V is bitwise.
- Executor was wrong on one point: DenseTNT and NDPNet follow contract r3 (line 101, 103): up to three reads a seed, noise is the SECOND read, not the main one. Check the contract before quoting addendum 04 line 234 for these two models.
- On the owner's yes I owe AT ONCE (before 12-15 14:00): a file quoting his words that allows `baseline_main118_118_subset_02.sh` 0b1a662d. Then one supplement to contract r3 (fifth product for T3 = 118 main ledgers) written together with the NDPNet criterion of CL1197, reviewed, signed by the owner, frozen before the first DenseTNT label read.
- Due from executor: the same table for 07 and 08 as each ends (about 12-15 04:00), digest list of the 118 ledgers.
- My slip: in the draft I filled a digest from an 8-character prefix by invention; caught and replaced before the gate. Copy full digests from a tool result only.
- A `|` inside a regex of an output claim breaks commit_gate (AttributeError 'group').
- Next number: cl1203.
'''
t = topic.read_bytes().decode('utf-8')
assert '## CL1202 ' not in t
topic.write_bytes((t.rstrip('\r\n') + S).encode('utf-8'))
idx = M / 'MEMORY.md'
i = idx.read_bytes().decode('utf-8')
assert i.count('next cl1202;') == 1
idx.write_bytes(i.replace('next cl1202;', 'next cl1203 (DenseTNT noise baseline 118 asked of the owner 12-14 18:23);').encode('utf-8'))
print('ok')
