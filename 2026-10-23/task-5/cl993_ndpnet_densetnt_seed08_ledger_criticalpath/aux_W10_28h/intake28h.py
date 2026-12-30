"""28H local document and interface intake. No prior tests or imported tasks."""
from hashlib import sha256
from pathlib import Path
import stat
root = Path(__file__).resolve().parents[2]
pairs = [
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "DISPATCH_AUX_PC_28H",
    "12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8",
    "186d65453aee160b752511c2b787a3ba45935c217cf03042b8292561d53b15f4"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "AUX_W05_W10_NEXT_PC_28",
    "2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94",
    "d670527f4b529c6d3843638579bed73502bbbb9229974ed48ad6898ca3243595"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover",
    "AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C",
    "2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e",
    "19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28",
    "W10_HANDOFF_28",
    "c5b3641bcb096c763980a2331135c103f27334ebb718f85b4e45d1bfc87fc0d7",
    "19ad718a5e71c53c109493967ddb05d74dba0a77c7411365ea1b763bd2cdde28"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28",
    "AD2_CLOSURE_28B",
    "24bc464d1b84fc3ef065edb3dccb60c959f1e700d1668b8a7f542bed19fea64f",
    "a036f4a1713a043119ee88eed816f4d2334cdcf477555dc50fa8b9719f0543b1"
  ]
]
items = [
  [
    "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json",
    "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
    "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
  ],
  [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py",
    "739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py",
    "242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6"
  ],
  [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/R1_READER_SPEC_R3_FROZEN.md",
    "90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166"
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
    if name.endswith('R1_READER_SPEC_R3_FROZEN.md'):
        eq('W10 C33', '复用原 U32 行及其原区间' in lines[11],True)
print('28H administrative input: 11 supplied + 2 AD2 documents + 2 ordinary modules + 1 supporting R1 revision.')
