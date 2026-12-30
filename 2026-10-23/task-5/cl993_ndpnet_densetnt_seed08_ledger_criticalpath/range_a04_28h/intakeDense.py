"""28H local document and interface intake. No prior tests or imported tasks."""
from hashlib import sha256
from pathlib import Path
import stat
root = Path(__file__).resolve().parents[2]
pairs = [
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "DISPATCH_RANGE_AND_SOURCES_28H",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "RECEIPT_A04_COUNTS_AND_VIEWS_28E",
    "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218",
    "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2",
    "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e",
    "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
  ],
  [
    "cl1329_keyan11/range_a04_28d",
    "HANDOFF_A04_28D",
    "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec",
    "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
  ],
  [
    "cl1329_keyan11/range_a04_28d_distance",
    "HANDOFF_A04_DISTANCE_28D_01",
    "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c",
    "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
  ],
  [
    "cl1329_keyan11/range_a04_28e",
    "HANDOFF_COUNTS_28E",
    "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae",
    "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28d",
    "A04_DENSE_28D",
    "f1cbd54bf12fa994e8191180198b8ed708ec1e2328994665f05a02e0094cd155",
    "31134d65d3825efd62f0f6b68e34d27dab3917db51081a5aaf24cb35e61973be"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w09_origin28",
    "W09_W12_HANDOFF_28C_r3",
    "aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca",
    "25586006f5414f86766c5f615fd526c513680a296062c91f829134970f6affd3"
  ]
]
items = [
  [
    "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json",
    "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
  ],
  [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ]
]

def eq(key, value, expected):
    print(key, 'observed=',value,'expected=',expected,flush=True)
    if value != expected:
        raise SystemExit(1)

def check(name, expected):
    p = root / name
    st = p.lstat()
    eq(p.name+'.regular',stat.S_ISREG(st.st_mode) and p.resolve(strict=True)==p and
       not (getattr(st,'st_file_attributes',0) & 1024),True)
    b = p.read_bytes()
    eq(p.name,sha256(b).hexdigest(),expected)
    return b.decode('utf-8-sig').splitlines()

for folder, doc, pin, receipt in pairs:
    lines=check(folder+'/CLAIMS_'+doc+'.txt',receipt)
    eq(doc+'.last',lines[-1],'RESULT: PASS')
    eq(doc+'.after',lines[1],'draft sha256 after fill: '+pin)
    check(folder+'/'+doc+'.md',pin)
for name, pin in items:
    lines=check(name,pin)
print('28H Dense A04: eight document pairs plus owner scope and discipline.')
