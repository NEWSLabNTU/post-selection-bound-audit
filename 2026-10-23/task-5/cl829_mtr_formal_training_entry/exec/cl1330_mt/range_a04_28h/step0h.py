from pathlib import Path
from hashlib import sha256
import sys, re
from datetime import datetime

base=Path(__file__).resolve().parent
T=base.parents[3]
pairs=[
  [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
    "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218",
    "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
    "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e",
    "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
  ],
  [
    "cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md",
    "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec",
    "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
  ],
  [
    "cl1329_keyan11\\range_a04_28d_distance\\HANDOFF_A04_DISTANCE_28D_01.md",
    "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c",
    "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
  ],
  [
    "cl1329_keyan11\\range_a04_28e\\HANDOFF_COUNTS_28E.md",
    "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae",
    "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md",
    "de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9",
    "142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e"
  ]
]
single=[
  [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_aux_resume_28h.json",
    "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md",
    "1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\aux_mt_28.json",
    "82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\W21_AM2_28.tsv",
    "6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\RECEIPT_AM2_28.txt",
    "4518132154756ab5e4d39427505cb1fe8820d7626556c75caa602a2377bf50a6"
  ],
  [
    "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  [
    "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  [
    "C:\\Users\\12254\\.codex\\skills\\research-core\\SKILL.md",
    "2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
  ],
  [
    "C:\\Users\\12254\\.codex\\skills\\research-analysis\\SKILL.md",
    "c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
  ],
  [
    "cl958_reviewer_tools_v6\\r3\\gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
  [
    "cl958_reviewer_tools_v6\\r3\\commit_gate.py",
    "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
  ],
  [
    "cl958_reviewer_tools_v6\\r3\\review_rules.py",
    "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
  ],
  [
    "cl958_reviewer_tools_v6\\r3\\README_v6.md",
    "71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9"
  ]
]

def check(label,actual,want):
    print(label, 'observed=',repr(actual),'expected=',repr(want),flush=True)
    if actual!=want:
        raise SystemExit(1)

def verify(p,want):
    check(str(p)+' present',p.is_file(),True)
    body=p.read_bytes()
    check(p.name+' SHA256',sha256(body).hexdigest(),want)
    return body

if __name__=='__main__':
    print('PC',datetime.now().astimezone().isoformat())
    check('script before',sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    for name,hd,hr in pairs:
        p=T/name
        receipt=p.with_name('CLAIMS_'+p.stem+'.txt')
        lines=verify(receipt,hr).decode('utf-8-sig').splitlines()
        check(receipt.name+' tail',lines[-1],'RESULT: PASS')
        check(p.name+' bound',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+hd])
        verify(p,hd)
    for name,h in single:
        verify(T/name,h)
    check('script after',sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    print('files',2*len(pairs)+len(single),'pairs',len(pairs),'STEP0 PASS')
