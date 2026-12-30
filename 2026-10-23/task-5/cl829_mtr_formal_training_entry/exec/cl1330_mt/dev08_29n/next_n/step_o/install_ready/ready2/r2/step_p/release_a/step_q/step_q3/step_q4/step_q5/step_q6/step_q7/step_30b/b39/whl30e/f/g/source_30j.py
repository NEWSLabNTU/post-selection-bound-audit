"""30J / 2. Only ordinary source text, administrative anchors and issuer index. No references followed."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "22": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py",
    "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
  ],
  "24": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
    "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
  ],
  "167": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py",
    "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
  ],
  "169": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py",
    "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
  ],
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "279": [
    "cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh",
    "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
  ],
  "280": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/rehearse_mtr.py",
    "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
  ],
  "1276": [
    "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
    "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
  ],
  "1277": [
    "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
    "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
  ],
  "3034": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
    "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
  ],
  "3052": [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_START_PC_20261226.md",
    "e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "8876": [
    "cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt",
    "e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"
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

import re
from pathlib import PureWindowsPath
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
for tag in PINS:
    t=int(tag)
    lines=read(t).decode('utf-8-sig').splitlines()
    print('scope',t,len(lines),'source lines. Observational extracts below; no validation repeated.')
    for n,L in enumerate(lines,1):
        if t==8876:
            if n<4 or n>len(lines)-4 or re.search('a1|groups',L,re.I) and not re.fullmatch('.*[a-f0-9]{64}.*',L):
                print('PAIR',t,n,L[:210])
        elif t in (1277,1276,234,3034,3052):
            if re.match('^C[0-9]+ [|] sha [|] ',L):
                f=PureWindowsPath(L.split('|')[2].strip()).name
                if f.endswith(('.py','.sh','.md','.json','.tsv','.in','.txt')):print('REF',t,n,L.split('|')[0].strip(),f)
            elif re.search(r'整件|清单|A1[. ]|groups|签发|分组|[Ss]03|摘要表|哈希表',L) and not L.startswith('SUPERSEDED'):
                print('ADM',t,n,re.sub('[0-9a-f]{64}','<pin>',L[:300]))
        elif t==3322:
            if re.search('a1|group',L,re.I):print('STRUCT',n,re.findall(r'"([a-zA-Z0-9_.@-]*(?:[aA]1|[gG][rR][oO][uU][pP])[a-zA-Z0-9_.@-]*)"\s*:',L))
        elif (t==280 and (n<92 or 149<=n<=218)) or (t==279 and re.search('full|python|[Ss]03|rehears|sha256',L)) or (t==24 and n<81) or (t in (22,169,167) and re.search(r'\bdef |identit|provenance|manifest|groups|A1|window_id',L)):
            print('SRC',t,n,L)
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
