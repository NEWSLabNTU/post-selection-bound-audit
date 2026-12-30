"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C5045": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C6804": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "C5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "C5491": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt",
  "e387d72372f1a942dc56aff6b453ef3683d61ceb821959f9b0d08d32372b68d7"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C4610": [
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
  "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
 ],
 "C5554": [
  "cl_mainline_coord_resume_20261226/takeover/records/test_placement_29m_r2.txt",
  "a6a8a04b3ee54eecaaaa31e082aa8d56e0d706de29d9282571da64ea6c79ef11"
 ],
 "C7620": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
  "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
 ],
 "C7621": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.request.in",
  "08dd30dd88c68ac7a8cff8de5318ac5d08330d87797891ec194c7a7d59900116"
 ],
 "C7622": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
  "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
 ],
 "C7623": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.request.in",
  "2854c756b4f05583187af5be8e220cbe1e64d1b2449b74713f92fc0e6679c315"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/sources_29n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    pair("C5490","C5491")
    for k in ("C5043","C4607","C3206","C5045","C6804","C5180","C5460","C4622","C4610","C5554"):
        raw(k)
    for k in ("C7620","C7621","C7622","C7623"):
        data=json.loads(raw(k))
        log('template fields',k, sorted(data))
        for field,obj in data.items():
            if type(obj)==dict and 'bundle' in obj:
                log('envelope key',field,'step',obj.get("step"),'code root',obj['bundle'],
                    'member count',len(obj.get('members',{})),'keys',sorted(obj))
                if type(obj.get('members'))==dict:
                    log('software names',sorted(n for n in obj['members'] if n.endswith('.py')))
    # Read only deployment text, never unpack payloads. Output line ranges for
    # the ordinary declaration only, with no research/admin identities.
    for i,line in enumerate(lines('C5040'),1):
        if 1690<=i<=1785 and len(line)<250 and ('.py' in line or 'bundle_s0' in line or 'MANIFEST' in line):
            log('shell-source',i, line[:230])
    me()
