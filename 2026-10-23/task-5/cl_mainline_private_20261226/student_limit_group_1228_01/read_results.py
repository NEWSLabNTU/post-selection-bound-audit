from pathlib import Path
import hashlib
for f,h in [["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_BOTH_ENDS_20261227.md","a38def65abc165fadcb405e1a8c863c34fb801a439b94082c80be173be818f0c"],["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_DEBT_20261227.md","c828bc63a85a9bff247bb6e7a964c936af8b7c1f5e3d433543380deb8978b451"],["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.md","98f1bad475abbef4218d4bd5934349c38732fb33e249796faa58ae20402d37f7"]]:
    p=Path(f)
    hits=[]
    for t in p.parent.glob('CLAIMS_'+p.stem+'*.txt'):
        r=t.read_text(encoding="utf-8-sig")
        if r.strip().endswith("RESULT: PASS") and h in r.lower():hits.append(t.name)
    print('review',p.name,'matched binding and PASS receipts',hits,'expected match for transferred records')
    if not hits:break
    v=hashlib.sha256(p.read_bytes()).hexdigest()
    print("observed",v,"expected",h)
    assert v==h
    for i,t in enumerate(p.read_text(encoding="utf-8-sig").splitlines(),1):
        if any(k in t for k in ['0.90','NDPNet','Wayformer','AutoBot','WOMD','[−0.','0.220','MAINLINE_BOARD','合并','主线总表','S 减 CG','S−CG','S−N6','还原','S 减借']):print(i,t[:300])
