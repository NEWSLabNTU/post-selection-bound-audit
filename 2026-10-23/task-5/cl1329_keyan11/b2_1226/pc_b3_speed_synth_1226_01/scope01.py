from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def read(p,h):
    check('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    check(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(rel,h,hc):
    p=T/rel
    c=read(p.with_name('CLAIMS_'+p.stem+'.txt'),hc)
    check('last line',c[-1],'RESULT: PASS')
    check('signed body',c[1],'draft sha256 after fill: '+h)
    return read(p,h)

import re,json
for tag,(rel,h) in {"C01":["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md","e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12"],"C02":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62"],"C03":["cl_mainline_owner_20261226/OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt","eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5"],"C07":["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_pre06/rehearsal/read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],"C08":["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"C09":["cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md","e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"],"C10":["cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_B3_CROSSWALK_20261226.txt","38cf11eff1ac90a3a45139218bed7e45c276b10978b335dd8577d89783d0e758"],"C11":["cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402"],"C12":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_NOTE_COORD_STATIONARY_BEFORE_06_20261226.txt","da082a650d1c3c2f3a4f3cdb03ca5315bee1b8474bc88996186d80906d78c56e"],"C13":["cl_mainline_coord_resume_20261226/takeover/TAKEOVER_RECEIPTS_20261226_r2.md","195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246"],"C19":["cl_mainline_coord_resume_20261226/takeover/PAPER_RECEIPTS_20261226.md","f143aa195d23c233e5d7608f20936a41eb5da0c21b3ca5824ae673b0fa663ed2"],"C20":["cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md","b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10"],"C21":["cl_mainline_threeway_20261226/CLAIMS_NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.txt","69ff4f28d68d763df4976bd0942dc4bbf657c9944dc262152a82e31fbc144cfd"],"C22":["cl_mainline_threeway_20261226/CLAIMS_PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_2.txt","3ac1eaba2901637bf9ea82abad7821328b66b5107d6fe22c34e3bf70a55f9b4a"],"C41":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C04":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_SPEED_SYNTH_20261226.md","2b5d1babe4d54ac4a6f8eee20c8a644863b4e84062f37c6dbd5bd29ac9ac98b3"],"C05":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_B3_SPEED_SYNTH_20261226.txt","3cef781b71e04c55f3750313ee4dc0657935be4089ef34e04a3c09017995935e"],"C06":["cl1329_keyan11/b2_1226/b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],"C14":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"C15":["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],"C16":["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"],"C17":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/dispatch01.py","99f7ab7d5f3a3a528df1605dc8adc8cc42c704883b66a4fe86fa83dc7bf42ac4"],"C18":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/sources01.py","8183449197e8a1e782e9a96c7ff0e0c43386238ccac3c4878753eefc957cb79f"],"C23":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/dispatch01.txt","55ecacf4dde69d6527024465274fc4cabe5b085e36c5083c134867b46ae35a73"],"C24":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/sources01.txt","8def2a36f096dd52cc03b828f0baf999cd2c0e42f33c3d995979213db03ee43f"],"C25":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/speed_arrays.py","1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686"],"C26":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/fixture.py","0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2"],"C28":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/check_speed.py","43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0"],"C29":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/excerpt01.txt","2be1689a04a4d1cbe16817b3dcfafcba8e2f676307d4822ae040bbf64a71ac78"],"C30":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/viewdiag01.txt","6742e2e52d5db796fdfd153e7bdefe23f570b0eb2beaf9342011c32d30381de9"],"C31":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/repair01/reason.diff","37d86a4489e6a1271cc9ffb2ea47444bcf8410595e5c513c427a6b24260a0768"],"C32":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/excerpt02.txt","330737f7b382324c541b851a8a80a4098c318afa285363c664127bfd83c8f8b7"],"C33":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/viewdiag01.ps1","125966c0c444e9a15cacd9fb14724f570caaab8693c360ac8fe72d8d0fe438e4"],"C34":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/excerpt01.ps1.txt","8c02a5a7b9bb32ccdf43372ff3c51a831d3d587af4324ea5b01d0daf5014d60b"],"C35":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/repair01/excerpt02.ps1","d467e25661326db9749e58ec70581d25f9cc3122b2f3443c8faacf36e98a8ec1"]}.items():
    print('file',tag)
    read(T/rel,h)
print('expected',35,'documents/tools/records observed',35,'identities')
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
marker=('第三批按新便条先'+'两格速度').encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0
calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if marker in b and not first:first=n
        if not first or b'call"' not in b:continue
        try: item=json.loads(b)['payload']
        except (ValueError,KeyError): continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        calls.append((n,item.get('name'),sorted(set(m.group() for m in risk.finditer(arg))),sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|ps1|diff|jsonl)\b',arg)))))
print('Codex own record',log,'range',first,last,'calls',len(calls))
for c in calls: print('operation',*c)
print('Lexical scan on original calls incl literals, not evidence of filesystem operations. Expected no destructive actions. Variables, nested calls, and later steps accounted for manually.')
