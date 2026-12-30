from pathlib import Path
files=[["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md","cd2d3c04c8f7997c6a75c987c56f45bbe5f7e233abe789ccfb7900744907e3e1"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_THEORY_AND_R13_20261228.md","08688baca405c1e27f5251c3291c3538d4d461f7bd6bbac9c1a2cf8714d50a3e"],["cl_mainline_private_20261226\\fixed_weights_direction_1227_01\\FIXED_WEIGHTS_AND_DIRECTION_20261228.md","d6aa7bf7e4828a3a537aa754f6d1cd8e54e7d5dd6189c0f745c29525bce324a3"]]
for f,h in files:
    p=Path(f)
    print(p.name,h)
    for r in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
        lines=r.read_text(encoding="utf-8-sig").splitlines()
        print(r.name,lines[1],lines[-1])
        print([l[:125] for l in lines if l.startswith('claim ') or l.startswith('flags: ')])