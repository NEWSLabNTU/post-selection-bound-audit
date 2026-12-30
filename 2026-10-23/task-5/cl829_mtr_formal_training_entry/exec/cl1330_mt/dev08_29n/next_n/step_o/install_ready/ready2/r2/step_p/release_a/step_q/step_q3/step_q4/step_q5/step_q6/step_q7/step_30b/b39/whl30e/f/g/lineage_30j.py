"""30J / 2. New evidence: deterministic expected A1 serialization, not the observed file or a new credential."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1346": [
    "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
    "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
  ],
  "1347": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/storage.py",
    "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
  ],
  "7936": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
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
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
for i in (1346,1347,7936,1302):
    lines=read(i).decode('utf-8-sig').splitlines()
    print('RANGE',i,len(lines))
    for n,line in enumerate(lines,1):
        if ((i==1346 and re.search(r'^def |^DELIVERED|(?i:\ba1\b|groups|F3\.request)',line))
            or (i==1347 and (11<=n<=25 or 39<=n<=55))
            or (i==7936 and (162<=n<=168 or 180<=n<=189))
            or (i==1302 and not line.lstrip().startswith('"') and re.search(r'^def request|^def materialize|^INDEX|sha256.*=|a1_sha256|groups_sha256|^def read',line))):
            print('LINE',i,n,re.sub('[a-f0-9]{64}','<pin>',line))
rows=read(234).decode('utf-8-sig').splitlines()
for n,l in enumerate(rows,1):
    if l.startswith(('|01_s06_f3|','|03_s07_f3|')):print('RULE',n,l)
for seed,qid,bid in (('06',1215,1216),('07',1254,1255)):
    q=json.loads(read(qid))['UNISSUED_TEMPLATE']
    b=json.loads(read(bid))
    for k in (b,b['fixed']):
        print('FIELDS',seed,sorted(k))
    for k,v in b['fixed'].items():
        if type(v)==dict:print('FIELDS',seed,k,sorted(v)[:30])
    print('ANCHORS',seed,{k:q[k]['sha256'] for k in ('a1','groups')})
    identity=q['identities_sha256']
    hypothetical=json.dumps(dict(identities_sha256=identity,windows=795),
           ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode('utf-8')+b'\n'
    print('DERIVED_ONLY',seed,'canonical A1 expected under original writer, never a file observation',len(hypothetical),h(hypothetical))
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
