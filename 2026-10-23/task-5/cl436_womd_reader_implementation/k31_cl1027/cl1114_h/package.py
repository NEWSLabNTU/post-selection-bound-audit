"""Codex read_thread current-turn command/patch scan and H archive reconciliation."""
from pathlib import Path
import re,hashlib,json
H=Path(__file__).resolve().parent
T=H.parents[2]
R=H/"records"
def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def check(label,observed,expected):
    print(label,"observed",observed,"expected",expected,flush=True)
    assert observed==expected,label
rows=[json.loads(x) for x in (R/"scope.jsonl").read_text("utf8").splitlines()]
flags=[]
for i,row in enumerate(rows,1):
    cmd=row.get("cmd","")
    if re.search(r"(?i)(?:^|[ ;&|'\"/])(?:rm|del|remove-item|move-item|ren|ssh|scp|sftp|rsync|git\s+(?:push|reset|clean)|stop-process|invoke-webrequest|curl|wget)(?:\s|$)",cmd):
        flags.append(i)
    for x in row.get("writes",[]):
        if H not in Path(x).resolve().parents:flags.append(i)
    role="tool"
    if re.search("ndpnet_densetnt_prep|NDP0[678]|INPUTS_H6",cmd):role="premise H6"
    elif re.search("step0|dispatch_reader_stage",cmd,re.I):role="premise intake"
    elif re.search("contract_r3|R1_READER",cmd):role="premise H1 H2 H3 H5"
    elif re.search("measure|bench",cmd):role="premise H4"
    elif re.search(r"accept|try0|run03|integration|[Pp]rojection|[Pp]olicies|dev35|reader_r2|ledger\.py",cmd):role="premise H2 H3 H5"
    elif "Get-Content" in cmd:role="background"
    print(i,role,row["id"],row.get("rc","add"))
print("range",len(rows),"keyword or write-root flags",flags)
for f,goal in [["step0.py","deb3b7caa91db4273fa308c9d64fd52d565c8732f23adcfebbc82b4ad36df498"],["cl1114_dispatch_reader_stage_h_main_read_rest_and_mtr/DISPATCH_CL1114_READER_STAGE_H_MAIN_READ_REST_AND_MTR.md","77f5344c9f938e386d2a2ea9dc39f5229ab8eb5a88682289a7d43a2ff7593845"],["candidate/main.py","d953eaa15f5cf31d7b08d64bf33a5cd5f7008fa784177a8bc2068c089551f6be"],["candidate/accept.py","d80f854822327a9be844a69fa95d22fdc9d2fe374783af99cfb33eb69f4489b5"],["candidate/fixture.py","5be20d690dbde68783687413228b90c4a61bfd2677f0519e7b1440c71a362448"],["candidate/measure.py","617c5b3e8b98b68480e9c93ae4ca4a8a2e3dd894aa43e33d6b92a1713aaa87e5"],["COVERAGE.tsv","71a60ae79afd7ca147b09a02f5df1a0caebd06a5f52e9c63792a4d648ebfa0ee"],["INPUTS_NDP.psv","1db8ceee749afc41406ba8e307ec2aca6790f954610bfbba2045622588181321"],["projection/projected.py","5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1"],["policies/policies.py","23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455"],["projection/check_projection.py","bb522ca536e9667760cc5c43e1e55c56f009cc038544ed8d0857c117a98045a5"],["policies/check_policies.py","3895bec971bfe938e555e9edea6829085f1840546801ddb161cb112b80bf4fd8"],["projection/PLAN.txt","10328f2e46eaacc7aa92998ae6bfa31d16b9ddec37d373c5006cad792fa3e78d"],["policies/PLAN.txt","ff144b339ad4b42bb14cdd51399874ee7ccacfdc186b38cfb408f12161d83bf6"],["cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py","1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd"],["cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/ledger.py","5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4"],["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh","4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8"],["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh","3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9"],["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP08_243_FORMAL_CL1017.sh","1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f"],["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/NDP06_243_FORMAL_LAUNCH_RECEIPT_20261209.json","932fe1394b12b19d3341922f918b71c77446cc6ab2c3169dd9ea16e58709188b"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md","e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/R1_READER_SPEC_R3_FROZEN.md","90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166"],["PLAN_H.md","c42002f5b727dd10f7189bcd301d18a0cb8c2388f34441f9901e1591c0f76c7a"],["candidate/accept_r2.py","7d518f725df09edb6bd811a4ed6ce3a99381432cb52f67931ddc5cc11a1c9351"],["COVERAGE_r2.psv","df3a24c43dd9690bf21d883adb7a4e16465d3b737a58ae78be56df7a9bc43e71"],["records/fix02.txt","ae9a993ddb3829d264903bc46047c4f1b1eb202495bb4ea22c20c179b361bdde"],["candidate/diagnose.py","18bace76f710b980c82badc221b4111809dd6a38c23ca391148078f82182b40a"],["candidate/main_r3.py","6a02f070ca261b45586775913f5e44e12a9c830ce783f8d2a40624506700136c"],["candidate/fixture_r3.py","d1261a0bbe3d49505ec4f6c8a6b8b9440824185666d41d18838cf24327349ce0"],["candidate/accept_r3.py","10b360ae01edfdf48ca16664a9a6862a1f80d7df0daa2800a73cd0435ee6fc63"],["records/fix03.txt","5bdf6cefe32156596a59847406d0aa7e4b55c5df04e8f314f412af297a00345f"],["cl436_womd_reader_implementation/k31_cl1027/cl1084_g/INPUTS_E7_DENSE.md","481acc0d0e313f3024b475727eaae21358622aa96e34302de605383079c0aa56"],["cl436_womd_reader_implementation/k31_cl1027/cl1084_g/CANDIDATE_READER_AMENDMENT_K31_r2.md","31044b773d41c0195765802e5b9b39fcf3b517f753d654223e69e0ff0ea15096"],["cl436_womd_reader_implementation/k31_cl1027/cl1084_g/REPORT_CL1084_G_r2.md","e9d146ef15cfacd93e444613a77bfca90f99435acca69034536bec78f698475b"],["records/integration02.txt","1031d8b744fa2bbb54eef85683a2578406dcfa1255abf8ccdc8de6c0fc4cf67b"],["records/measure.txt","5f1faad05b3387a72f069331c0cf80b08bd09252e99caf2ac45901e339d519ba"],["records/build.txt","aa8af9e9cf9e7f06a48f550d39bfc7b25ea8ee1545c011f550e339f8f9987f65"],["records/step0.txt","ef4dc70c86c599699dc43ee9ac4b798b076fd7971d89f6a1f4872bdffb408387"],["CLAIMS_PLAN_H.txt","a1fe227966518866d287939ed809928744deac2d0e6233093197e577b9f8a539"],["records/integration01.txt","f6dfa0b9a88834f34a668e6529325c4be919fd2b36fdf42cd5dd6c03a353c6d3"],["records/diagnose.txt","c41112fa034cbd319b17aec3c66082ef026e51b7a2f55ac1b899d6c715d17186"],["policies/records/POLICIES_01.txt","625c2b0011f1d46e37a988a951088da2242afd51a61b927157e18cbc141951f0"],["projection/records/test_01.txt","a78a13037e1c51dc4a37b96b3e8ecee0eddb0e42eee0b167d31b535685ce1577"],["policies/records/TOOL_SCOPE.txt","bab0d2590f4a62facb7f9bb5b89d9017e2a85befbe26d93c64902feb0125da5f"],["projection/records/TOOL_SCOPE.txt","606f7ef673a8aba2c16171453efbee14753e985a319da350f1acfb4e18f20d27"],["mtr/REPORT_MTR.md","4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed"],["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256","09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5"],["INPUTS_H6_NDPNET.md","f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652"]]:
    check(f,digest((T if f.startswith("cl") else H)/f),goal)
print("Bound runtime scripts and data products")
for name in ["DenseTNT","NDPNet"]:
    loc=R/("run03_"+name)
    path=loc/(name+".json")
    cfg=json.loads(path.read_bytes())
    base=loc/(name+"-result")
    j=json.loads((base/"joint.json").read_bytes())
    print(name,"manifest",digest(path),"joint",digest(base/"joint.json"),"summary",digest(base/"restricted_summary.json"))
    for k,v in cfg["code"].items():check(k,digest(T/k),v)
    for key,v in j["receipts"].items():
        d=base/key
        check(key,digest(d/"seed.json"),v)
        s=json.loads((d/"seed.json").read_bytes())
        check("components",digest(d/"components.npz"),s["components"])
        check("actions",digest(d/"actions.jsonl"),s["rows"])
        check("active and registered",s["controls"]["K1"]["acted"]["S|F0"],20)
        check("S5 or S6",s["projection"]["site_index"],6 if name=="DenseTNT" else 5)
    check(name+" exit evidence",(R/("integration03_"+name+".txt")).read_text("utf8").strip().splitlines()[-1],"H1 H2 H3 H5 H6 synthetic PASS")
for p in ["projection/records/test_01.txt","policies/records/POLICIES_01.txt","mtr/CLAIMS_REPORT_MTR.txt"]:
    check(p,"PASS" in (H/p).read_text("utf8").strip().splitlines()[-1],True)
print("PACKAGE PASS")
