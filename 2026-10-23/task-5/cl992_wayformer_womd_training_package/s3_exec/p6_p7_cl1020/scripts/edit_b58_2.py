"""Draft B58: C48 points at the start step's own record in rehearsal 01, case fd (step 2 alone, segment 1 sealed, the ledger not started)."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B58_draft.md'
t = f.read_bytes().decode()
old = "C48 | line | @REC\\READ_C58_04_241.txt | @LINE:CHECK zb_later_step_arms | contains \"FAIL arm ended with rc 2\""
assert t.count(old) == 1
t = t.replace(old, "C48 | line | @REC\\READ_C58_01_241.txt | @LINE:a main segment or its hand-over stopped | contains \"handover\\\": \\\"stopped\"")
old = 'the ledger does not start, nothing is lost, and the chain stays held; I would report.'
assert t.count(old) == 1
t = t.replace(old, 'the ledger does not start, segment 1 stays sealed, and the chain stays held; I would report.')
f.write_bytes(t.encode())
