"""Draft B58: the final rehearsals are 06 (stand-ins) and 07 (real programs); what failed in 01 to 04 is told."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B58_draft.md'
t = f.read_bytes().decode()
for old, new in [
    ("I gave the driver the same settings (rehearsal 05); the gate was not touched.\n- Versions 1 and 2 are kept in `code\\superseded\\cl1058_v1` and `cl1058_v2`; the changes and reasons are in `scripts\\patch_cl1058_v2.py` [C50] and `patch_cl1058_v3.py` [C51]. Rehearsal 01 ran with version 1 @R01TEXT.",
     "I gave the driver the same settings (05 and 07); the gate was not touched.\n"
     "- **Rehearsal 04 failed 3 of 46 checks** [C57]. All three causes were in my driver. 01 and 04 ran at the same time under the same tmux names [C58]. The let-go step of case fc was sent four minutes late, because the older waiter of segment 1 writes no `segment_start` event; by then the start step had completed, and the step refused for that reason. In za I took the moment of asking before the pause had been asked for; it is now the moment the pause takes the release file, as in CL1038. No check and no program under test was changed for this [C59]. 06 is the whole set again.\n"
     "- **Rehearsal 01** ran with version 1 and failed for the tmux reason [C48]. Four of its steps were still waiting when I last looked [C58]. I sent no signal; they end by their own limit [N01].\n"
     "- Earlier versions are kept in `code\\superseded\\cl1058_v1` to `_v3`; the changes and reasons are in `scripts\\patch_cl1058_v2.py` [C50], `patch_cl1058_v3.py` [C51] and `patch_cl1058_v4.py` [C59]."),
    ("rehearsal_cl1058_01` to `_05`, on the CPU. Nothing of the last two is left", "rehearsal_cl1058_01` to `_07`, on the CPU. Nothing of the last two is left"),
    ("C48 | line | @REC\\REHEARSAL_CL1058_01_console.txt | @LINE:CHECK fd_refused | contains \"@FD01\"", "C48 | line | @REC\\READ_C58_04_241.txt | @LINE:CHECK zb_later_step_arms | contains \"FAIL arm ended with rc 2\""),
    ("C53 | line | @REC\\REHEARSAL_CL1058_01_console.txt | 4 | contains \"2026-12-13 00:28\"", "C53 | line | @REC\\PRE_RUN_SHA_CL1058_01.txt | @LINE:2026-12-13 | contains \"2026-12-13 00:28:15\""),
    ("N01 | nocode", "C57 | line | @REC\\REHEARSAL_CL1058_04_console.txt | @LINE:RESULT | contains \"RESULT FAIL 43/46\"\nC58 | sha | @REC\\READ_C58_04_241.txt | @SHA\nC59 | sha | @P\\scripts\\patch_cl1058_v4.py | @SHA\nN01 | nocode"),
]:
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)
f.write_bytes(t.encode())
g = Path(__file__).resolve().parent / 'expand_b58.py'
t = g.read_bytes().decode()
for a, b in (('CL1058_04', 'CL1058_06'), ('CL1058_05', 'CL1058_07')):
    assert t.count(a) == 1
    t = t.replace(a, b)
g.write_bytes(t.encode())
