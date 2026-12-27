from pathlib import Path
p=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/mtr-womd-codex-seat-takeover-20261222.md');s=p.read_text(encoding='utf-8')
a="12-22 17:16: owner said";i=s.index(a);j=s.index("**Why:** this seat works by slots")
new='''12-22 ~18:03 owner RULED (exec\\cl1330_mt\\tail08\\RULING_08B_OCERT_20261222.md, 99543af0): 08B only for the one row (stop at site139.py:117), once, original exit 1 kept and disclosed; one new number each for the O_CERT of 08 (after 08B passes) and 07 (independent: only needs 08 C production + both old waiters really ended and no certificate folder in the old numbers); start at >= 8,192 MiB free per program, same card in parallel when both fit, else 07 waits for 08B and 08 goes first; any failure stops that number, no retry; 08B is production acceptance only; receipt of 08 C is OURS (科研（11） only looks). Before sending: walk the exact program on made-up data, traceback sample from the SAME interpreter started by the original relative path, one difference review by a session that did not write it.

Code (tail08\\): 08B = b08_r2 (53 refusal cases + full size pass on the PC); O_CERT = ocert08_r3 / ocert07_r3 (seven case groups pass); PC intake = intake\\receive_tail.py; 139 rehearsal kit = walk139 (send139.py, one new folder /home/thsxw/MT_CL1330_08B_WALK_*); review brief = review\\BRIEF_20261222.md. Older b08, ocert_src, ocert08/07 and the _r2 order folders are superseded.
Local timer: look08.py sends the original hand-back command once on 12-23 09:55 (stem phaseC08_fin0955). Exit 0 -> terminal08\\owner08.py STEM SHA; stop mark -> b08_r2\\wire08b.py classify.

'''
s=s[:i]+new+s[j:]
s=s.replace('state of 06/07/08, what waits, and the closing-check risk of 08 C on 139','08 C on 139 ends 12-23 morning; 08B and the two new O_CERT numbers are ruled and coded, what is still to do before sending')
p.write_bytes(s.encode());print(len(s))
m=p.with_name('MEMORY.md');t=m.read_text(encoding='utf-8');k=[l for l in t.splitlines() if 'mtr-womd-codex-seat-takeover-20261222.md' in l];assert len(k)==1
m.write_bytes(t.replace(k[0],'- [MTR WOMD executor seat, back from Codex 12-22 17:07](mtr-womd-codex-seat-takeover-20261222.md) — CURRENT: owner ruled 08B + one new O_CERT number each for 08 and 07 (12-22 18:03); code in tail08 (b08_r2, ocert08_r3, ocert07_r3) tested on the PC only; 08 C ends 12-23 ~09:45, receipt is ours; science lock stays').encode())
