"""Bindings for 29L synthetic-only handoff. No data lookups."""
from pathlib import Path
import hashlib

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BOUND = {
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md": "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41",
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt": "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76",
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b",
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md": "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c",
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_DISTANCE_28D_01.md": "bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b",
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md": "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f",
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md": "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218",
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md": "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b",
    "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md": "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/HANDOFF_DENSE_PORT_28H.md": "ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/HANDOFF_DENSE_28K.md": "05727901186fa8dc01e1be09109c0c6a5fa26fe77eff37793673b0b08d681dcb",
    "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md": "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c",
    "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md": "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28d/A04_DENSE_28D.md": "f1cbd54bf12fa994e8191180198b8ed708ec1e2328994665f05a02e0094cd155",
    "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt": "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/CLAIMS_HANDOFF_DENSE_PORT_28H.txt": "58a6e21a5dc4816bf19663c90dcf3d1030de793d67910b95c647ff0eeed1eefd",
    "cl1329_keyan11/range_a04_28d_distance/CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt": "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e",
    "cl1329_keyan11/range_a04_28e/CLAIMS_HANDOFF_COUNTS_28E.txt": "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28d/CLAIMS_A04_DENSE_28D.txt": "31134d65d3825efd62f0f6b68e34d27dab3917db51081a5aaf24cb35e61973be",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/CLAIMS_HANDOFF_DENSE_28K.txt": "c8d0d17adcde0e2ffb12907a1d0d4d979dd051796953fdf70f583f7dd8b2b552",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/dense_port.py": "431a1a621e7541a58da622f54a3e8ce0511584a14f58fb31dff63ab9aed36b18",
    "cl1329_keyan11/range_a04_28d_distance/history_d1.py": "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281",
    "cl1329_keyan11/range_a04_28d_distance/summary_d1.py": "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36",
    "cl1329_keyan11/range_a04_28e/counts_e.py": "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb",
    "cl1329_keyan11/range_a04_28h/route_h.py": "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1308_dense_receive/B1_r2/package/entry/shared_actions.py": "36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py": "f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py": "76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/ledger.py": "5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/features_v1.py": "7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/cache_build.py": "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1308_dense_receive/B1_r2/package/cl1306_keyan10/dense/b12.py": "77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/transfer.py": "c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4",
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl247_core.py": "4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db",
    "cl958_reviewer_tools_v6/r3/gate_all.py": "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
}

def equal(label, actual, expected):
    print(label, 'observed='+str(actual),'expected='+str(expected),flush=True)
    if actual != expected:
        raise SystemExit(2)


for rel, pin in BOUND.items():
    path = ROOT/rel
    equal(path.name,hashlib.sha256(path.read_bytes()).hexdigest(),pin)
    if path.name.startswith("CLAIMS_"):
        doc=path.with_name(path.name[7:-4]+".md")
        expected=BOUND[doc.relative_to(ROOT).as_posix()]
        lines=path.read_text(encoding="utf-8-sig").splitlines()
        equal('receipt',lines[-1],'RESULT: PASS')
        equal('correspondence',lines[1],'draft sha256 after fill: '+expected)

release=(ROOT/'cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv').read_text(encoding="utf-8-sig")
for skill in ('research-core','research-analysis'):
    pin=next(line.split()[1] for line in release.splitlines() if line.split()[:1]==[skill])
    f=Path('C:/Users/12254/.codex/skills')/skill/'SKILL.md'
    equal(skill,hashlib.sha256(f.read_bytes()).hexdigest(),pin)
print("ORDINARY SOURCES PASS")
