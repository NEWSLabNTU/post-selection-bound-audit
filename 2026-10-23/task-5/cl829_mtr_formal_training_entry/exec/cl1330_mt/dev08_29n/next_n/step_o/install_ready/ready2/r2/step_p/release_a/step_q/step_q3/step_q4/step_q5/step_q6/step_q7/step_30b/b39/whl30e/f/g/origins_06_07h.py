"""30H / 3, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "22": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py",
    "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
  ],
  "23": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "24": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "26": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
    "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
  ],
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "235": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
    "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
  ],
  "279": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh",
    "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
  ],
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "870": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
    "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "1007": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md",
    "feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1258": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json",
    "281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "4617": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
    "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "5180": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
    "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
  ],
  "5597": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
    "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
  ],
  "6011": [
    "cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md",
    "35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100"
  ],
  "6328": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
    "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
  ],
  "6402": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md",
    "ec926f50191aeb736cdf75e31973bfa66388add07952360fd0ebfca47bd2f020"
  ],
  "6513": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
    "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
  ],
  "6804": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
    "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
  ],
  "7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ],
  "7936": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
  ],
  "8300": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md",
    "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
  ],
  "9050": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
    "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)
import json,re
if __name__=='__main__':
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    B={int(i):read(int(i)) for i in PINS}
    def js(i):return json.loads(B[i])
    def lines(i):return B[i].decode('utf-8-sig').splitlines()
    def trim(l):
        return re.sub(r'[a-fA-F0-9]{64}', '<digest>',l[:500])
    def hits(i,exp,skip=None):
        for n,l in enumerate(lines(i),1):
            if re.search(exp,l,re.I) and (not skip or not re.search(skip,l,re.I)):
                print('L',i,n,trim(l))
    for i in (234,4617,5180,5597,6011,6328,6402,6513,6804,7930,8300,9050,1007):
        hits(i,r'\bA1\b|groups|a1_identity|A1_|实字节|原子核销|原子对账|共用日志|票号|核销接|核销程|独占号|同次|回收|reconcil|source.*ledger',r'^(?:SUPERSEDED|C[0-9]+\s*\||READ |WRITE |RUN |NOWRITE |CHECK )')
        hits(i,r'^C\d+\s*\|\s*sha\s*\|.*?(?:\.(?:py|md|in) |\.sh |[\\/][^\\/]*admin[^\\/]*\.(?:json|txt) )',r'^((?!A1|group|reconcil|lease|valid|desk|access_io|guard|custod|prefl|claim|holder|gather|receipt|gate26_pc01|HOLDER|ENTRY|RESERVE|BINDING|MTR_FULL|source.*ledger|LOG_).)*$')
    for i in (22,23,24,26,169,235,279,281,916,5046,7936):
        hits(i,r'(?:(?:^|\s)def [A-Za-z_]+|\bA1\b|groups|sha256|tally|reserve|unlock|B10|order_gate|open_h5|log_(?:head|end)|close\(|fsync|logfile|exclusive|flock|issued|append_|release_|consum|reconcil|bind\(|reserve\(|commit\(|failure_)' if i not in (235,279) else r'groups|\bA1\b|a1_|primary/|^#.*[Ll]og')
    for i in (1215,1216,1254,1255,1256,1184):
        o=js(i)
        if 'UNISSUED_TEMPLATE' in o:
            q=o['UNISSUED_TEMPLATE']
            print('REQUEST',i,'a1',q['a1']['sha256'],'groups',q['groups']['sha256'],'unlock roles',sorted(q['unlocks']))
        elif 'fixed' in o:print('BIND',i,sorted(o['fixed']),o['previous'],o['substitution'])
        else:print('SHAPE',i,sorted(o))
    print('07SOURCE',js(1258)['keeper_pin'],h(B[1257]),js(1258)['base_sha256'],js(1258)['step'])
    print('07CONTROL',sorted(js(1185)['slots']['03_s07_f3']['control_files']))
    hits(1257,r'(?:^def |^STEP|^SCOPE|^TEMPLATE|^INPUTS|^FIXED|prior|issue\b|lineage|atomic|reserve)')
    hits(995,r'^def |keeper|route\.')
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
