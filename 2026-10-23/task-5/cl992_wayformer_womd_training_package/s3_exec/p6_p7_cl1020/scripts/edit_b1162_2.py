"""Second version of the CL1162 draft: tags only, after the gate's four annotation refusals."""
from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B1162_draft.md'
t = f.read_text(encoding='utf-8')
for a, b in (("not only until the multi-object run has passed its gate [N01].", "not only until the multi-object run has passed its gate [C08][N01]."),
             ("they are small or only read [N01].", "the change does not touch their paths [C34][C35]."),
             ("1. all segments sealed below `/home`, none below `/mnt/evo`;", "1. all segments sealed below `/home`, none below `/mnt/evo` [C34][N01];"),
             ("and your supplement, as before [N01].", "and your supplement, as before [C50]."),
             ("N01 | nocode", "C50 | sha | T5\\cl1063_gate_cl1058_f1_z_wfwomd\\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | @SHA\nN01 | nocode")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
f.write_bytes(t.encode())
