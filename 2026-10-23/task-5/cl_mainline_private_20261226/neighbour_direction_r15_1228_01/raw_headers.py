from pathlib import Path
from hashlib import sha256
for s,h in [["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md","8048eabd9287861f8028ad00d7c359b7d28b2e70f361cfefaf6a955b8b7098f2"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md","98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7"],["cl_mainline_private_20261226\\conditional_mean_oof_1228_01\\OOF_MEAN_BOUND_20261228.md","7fc73cff786a323190065c05bc817d6790c1e3c02ab894b0109537c284e612cf"]]:
    p=Path(s)
    print("requested",p.name,h)
    print("raw file SHA",sha256(p.read_bytes()).hexdigest())
    receipt=p.with_name("CLAIMS_"+p.stem+".txt")
    print("receipt",receipt,receipt.is_file())
    if receipt.is_file():
        l=receipt.read_text(encoding="utf-8-sig").splitlines()
        print('raw lines',len(l))
        print(*(l[:3]+l[-5:]),sep='\n')
    print("file start",p.read_text(encoding='utf-8-sig')[:230])